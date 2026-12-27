---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Amazon CodeDeploy Agentic Access
  operation_count: 54
  slug: amazon-codedeploy-agentic-access
  summary_line: 54 operations · 33 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://codedeploy.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and managing CodeDeploy applications
  name: Amazon CodeDeploy Applications API
  phrasing_intents:
  - id: BatchGetApplications
    intent: Get several CodeDeploy applications
    question: How do I look up details for a batch of CodeDeploy applications at once?
  - id: CreateApplication
    intent: Create a CodeDeploy application
    question: How do I register a new application with CodeDeploy?
  - id: DeleteApplication
    intent: Delete a CodeDeploy application
    question: How do I remove an application I no longer deploy?
  - id: GetApplication
    intent: Get one CodeDeploy application
    question: What details are stored for a single CodeDeploy application?
  - id: ListApplications
    intent: List CodeDeploy applications
    question: Which applications are registered with my CodeDeploy account?
  - id: UpdateApplication
    intent: Rename a CodeDeploy application
    question: How do I rename an existing CodeDeploy application?
  phrasing_ops: 6
  slug: amazon-codedeploy-applications-api
- baseURL: https://codedeploy.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Operations for creating and monitoring deployments
  name: Amazon CodeDeploy Deployments API
  phrasing_intents:
  - id: BatchGetDeployments
    intent: Get several deployments at once
    question: Can I fetch up to 25 deployments by their IDs in one call?
  - id: CreateDeployment
    intent: Deploy an application revision
    question: How do I deploy a new revision of my application to a deployment group?
  - id: GetDeployment
    intent: Get one deployment's details
    question: What's the status and progress of a specific deployment?
  - id: ListDeployments
    intent: List deployments in a deployment group
    question: Which deployments have been run in a deployment group?
  - id: StopDeployment
    intent: Stop an ongoing deployment
    question: How do I halt a deployment that's in progress?
  phrasing_ops: 5
  slug: amazon-codedeploy-deployments-api
- baseURL: https://codedeploy.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The AWS CodeDeploy API from Amazon CodeDeploy — 47 operation(s) for aws codedeploy.
  name: Amazon CodeDeploy AWS CodeDeploy API
  phrasing_intents:
  - id: AddTagsToOnPremisesInstances
    intent: Add tags to on-premises instances
    question: How do I tag on-premises instances so I can group them by environment?
  - id: ListTagsForResource
    intent: List tags on a CodeDeploy resource
    question: Which tags are applied to a CodeDeploy application or deployment group?
  - id: RemoveTagsFromOnPremisesInstances
    intent: Remove tags from on-premises instances
    question: How do I remove a tag from on-premises instances I no longer use?
  - id: BatchGetApplicationRevisions
    intent: Get several application revisions
    question: Can I fetch information about multiple revisions of an application in one call?
  - id: GetApplicationRevision
    intent: Get one application revision
    question: How do I see the source location of a single application revision?
  - id: ListApplicationRevisions
    intent: List an application's revisions
    question: Which revisions have been registered for my application?
  - id: RegisterApplicationRevision
    intent: Register a new application revision
    question: How do I register a new revision of an application with CodeDeploy?
  - id: BatchGetApplications
    intent: Get several applications
    question: Can I fetch information about multiple applications at once?
  phrasing_ops: 47
  slug: amazon-codedeploy-aws-codedeploy-api
artifact_total: 1077
asyncapis:
- description: ''
  name: Amazon Codedeploy Webhooks
  slug: amazon-codedeploy-webhooks
collections:
- collection_type: postman
  name: AWS CodeDeploy Applications API
  slug: postman-amazon-codedeploy-applications-api
- collection_type: postman
  name: AWS CodeDeploy Applications Deployments API
  slug: postman-amazon-codedeploy-deployments-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.AddTagsToOnPremisesInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-addtagstoonpremisesinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetApplicationRevisions API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetapplicationrevisions-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetApplications API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetapplications-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentGroups API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymentgroups-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymentinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeployments API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeployments-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentTargets API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymenttargets-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetOnPremisesInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetonpremisesinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ContinueDeployment API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-continuedeployment-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateApplication API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-createapplication-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeployment API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeployment-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeploymentConfig API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeploymentconfig-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeploymentGroup API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeploymentgroup-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteApplication API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deleteapplication-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteDeploymentConfig API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletedeploymentconfig-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteDeploymentGroup API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletedeploymentgroup-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteGitHubAccountToken API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletegithubaccounttoken-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteResourcesByExternalId API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deleteresourcesbyexternalid-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeregisterOnPremisesInstance API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-deregisteronpremisesinstance-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetApplication API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getapplication-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetApplicationRevision API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getapplicationrevision-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeployment API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeployment-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentConfig API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentconfig-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentGroup API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentgroup-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentInstance API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentinstance-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentTarget API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymenttarget-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetOnPremisesInstance API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-getonpremisesinstance-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListApplicationRevisions API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listapplicationrevisions-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListApplications API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listapplications-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentConfigs API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentconfigs-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentGroups API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentgroups-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeployments API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeployments-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentTargets API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymenttargets-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListGitHubAccountTokenNames API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listgithubaccounttokennames-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListOnPremisesInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listonpremisesinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListTagsForResource API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-listtagsforresource-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.PutLifecycleEventHookExecutionStatus API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-putlifecycleeventhookexecutionstatus-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RegisterApplicationRevision API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-registerapplicationrevision-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RegisterOnPremisesInstance API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-registeronpremisesinstance-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RemoveTagsFromOnPremisesInstances API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-removetagsfromonpremisesinstances-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.SkipWaitTimeForInstanceTermination API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-skipwaittimeforinstancetermination-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.StopDeployment API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-stopdeployment-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.TagResource API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-tagresource-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UntagResource API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-untagresource-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UpdateApplication API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-updateapplication-api
- collection_type: postman
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UpdateDeploymentGroup API'
  slug: postman-amazon-codedeploy-x-amz-target-codedeploy-20141006-updatedeploymentgroup-api
- collection_type: open
  name: AWS CodeDeploy Applications API
  slug: open-amazon-codedeploy-applications-api
- collection_type: open
  name: AWS CodeDeploy Applications Deployments API
  slug: open-amazon-codedeploy-deployments-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.AddTagsToOnPremisesInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-addtagstoonpremisesinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetApplicationRevisions API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetapplicationrevisions-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetApplications API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetapplications-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentGroups API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymentgroups-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymentinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeployments API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeployments-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetDeploymentTargets API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetdeploymenttargets-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.BatchGetOnPremisesInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-batchgetonpremisesinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ContinueDeployment API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-continuedeployment-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateApplication API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-createapplication-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeployment API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeployment-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeploymentConfig API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeploymentconfig-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.CreateDeploymentGroup API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-createdeploymentgroup-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteApplication API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deleteapplication-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteDeploymentConfig API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletedeploymentconfig-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteDeploymentGroup API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletedeploymentgroup-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteGitHubAccountToken API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deletegithubaccounttoken-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeleteResourcesByExternalId API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deleteresourcesbyexternalid-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.DeregisterOnPremisesInstance API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-deregisteronpremisesinstance-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetApplication API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getapplication-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetApplicationRevision API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getapplicationrevision-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeployment API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeployment-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentConfig API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentconfig-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentGroup API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentgroup-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentInstance API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymentinstance-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetDeploymentTarget API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getdeploymenttarget-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.GetOnPremisesInstance API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-getonpremisesinstance-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListApplicationRevisions API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listapplicationrevisions-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListApplications API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listapplications-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentConfigs API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentconfigs-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentGroups API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentgroups-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymentinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeployments API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeployments-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListDeploymentTargets API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listdeploymenttargets-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListGitHubAccountTokenNames API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listgithubaccounttokennames-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListOnPremisesInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listonpremisesinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.ListTagsForResource API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-listtagsforresource-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.PutLifecycleEventHookExecutionStatus API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-putlifecycleeventhookexecutionstatus-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RegisterApplicationRevision API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-registerapplicationrevision-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RegisterOnPremisesInstance API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-registeronpremisesinstance-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.RemoveTagsFromOnPremisesInstances API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-removetagsfromonpremisesinstances-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.SkipWaitTimeForInstanceTermination API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-skipwaittimeforinstancetermination-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.StopDeployment API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-stopdeployment-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.TagResource API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-tagresource-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UntagResource API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-untagresource-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UpdateApplication API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-updateapplication-api
- collection_type: open
  name: 'AWS CodeDeploy Applications #X Amz Target=CodeDeploy 20141006.UpdateDeploymentGroup API'
  slug: open-amazon-codedeploy-x-amz-target-codedeploy-20141006-updatedeploymentgroup-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/asyncapi/amazon-codedeploy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-codedeploy-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codedeploy/changelog/amazon-codedeploy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-codedeploy-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codedeploy/finops/amazon-codedeploy-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-codedeploy-finops.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codedeploy/rate-limits/amazon-codedeploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codedeploy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/rules/amazon-codedeploy-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codedeploy-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/rules/amazon-codedeploy-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codedeploy-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/rules/amazon-codedeploy-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codedeploy-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/vocabulary/amazon-codedeploy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codedeploy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/data-model/amazon-codedeploy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codedeploy-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-codedeploy/cli/amazon-codedeploy-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-codedeploy-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/codedeploy/latest/userguide/history.html
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/hosts/amazon-codedeploy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-codedeploy-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/vendors/amazon-codedeploy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-codedeploy-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-codedeploy/packages/amazon-codedeploy-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codedeploy-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://console.aws.amazon.com/support/home/?nc1=f_dr
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/cli/latest/reference/deploy/index.html
- group: commercial
  href: https://artifacts.apis.io/amazon-codedeploy/plans/amazon-codedeploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codedeploy-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codedeploy/
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/capabilities/amazon-codedeploy-capability-edges.yml
  title: Amazon CodeDeploy Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-codedeploy-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-codedeploy/overview
- group: agent
  href: https://artifacts.apis.io/amazon-codedeploy/agentic-access/amazon-codedeploy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codedeploy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codedeploy/security/amazon-codedeploy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codedeploy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codedeploy/security/amazon-codedeploy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codedeploy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codedeploy/security/amazon-codedeploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codedeploy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codedeploy/authentication/amazon-codedeploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codedeploy-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/codedeploy/latest/userguide/getting-started-codedeploy.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.aws.amazon.com/codedeploy/latest/userguide/auth-and-access-control.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/codedeploy/pricing/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/codedeploy/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/codedeploy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codedeploy/latest/userguide/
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
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/
- group: company
  title: ''
  type: BlogRSS
  url: https://aws.amazon.com/blogs/devops/tag/aws-codedeploy/feed/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/codedeploy/faqs/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/gp/aws/developer/registration/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/rules/amazon-codedeploy-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codedeploy-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/vocabulary/amazon-codedeploy-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codedeploy-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/json-ld/amazon-codedeploy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codedeploy-context.jsonld
- group: build
  href: https://artifacts.apis.io/amazon-codedeploy/packages/amazon-codedeploy-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codedeploy-packages.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codedeploy/well-known/amazon-codedeploy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codedeploy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codedeploy/well-known/amazon-codedeploy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codedeploy-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-codedeploy/mcp/amazon-codedeploy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-codedeploy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codedeploy/llms/amazon-codedeploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codedeploy-llms.txt
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/overlays/amazon-codedeploy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codedeploy-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/conformance/amazon-codedeploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-codedeploy-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/errors/amazon-codedeploy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-codedeploy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-codedeploy/lifecycle/amazon-codedeploy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-codedeploy-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codedeploy/terms/amazon-codedeploy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-codedeploy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/privacy/amazon-codedeploy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-codedeploy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/compliance/amazon-codedeploy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codedeploy-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-codedeploy/eligibility/amazon-codedeploy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-codedeploy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-codedeploy/ai-preferences/amazon-codedeploy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-codedeploy-ai-preferences.yml
created: '2026-03-16'
description: AWS CodeDeploy is a fully managed deployment service that automates software deployments to various compute services such as Amazon EC2, AWS Fargate, AWS Lambda, and on-premises servers. CodeDeploy makes it easier to rapidly release new features, helps avoid downtime during application deployment, and handles the complexity of updating your applications with in-place, blue/green, and canary deployment strategies.
examples:
- key_count: 2
  name: Amazon CodeDeploy Add Tags To On Premises Instances Input Example
  slug: amazon-codedeploy-add-tags-to-on-premises-instances-input-example
- key_count: 3
  name: Amazon CodeDeploy Alarm Configuration Example
  slug: amazon-codedeploy-alarm-configuration-example
- key_count: 1
  name: Amazon CodeDeploy Alarm Example
  slug: amazon-codedeploy-alarm-example
- key_count: 2
  name: Amazon CodeDeploy App Spec Content Example
  slug: amazon-codedeploy-app-spec-content-example
- key_count: 1
  name: Amazon CodeDeploy Application Already Exists Exception Example
  slug: amazon-codedeploy-application-already-exists-exception-example
- key_count: 1
  name: Amazon CodeDeploy Application Does Not Exist Exception Example
  slug: amazon-codedeploy-application-does-not-exist-exception-example
- key_count: 6
  name: Amazon CodeDeploy Application Info Example
  slug: amazon-codedeploy-application-info-example
- key_count: 2
  name: Amazon CodeDeploy Auto Rollback Configuration Example
  slug: amazon-codedeploy-auto-rollback-configuration-example
- key_count: 2
  name: Amazon CodeDeploy Auto Scaling Group Example
  slug: amazon-codedeploy-auto-scaling-group-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Application Revisions Input Example
  slug: amazon-codedeploy-batch-get-application-revisions-input-example
- key_count: 3
  name: Amazon CodeDeploy Batch Get Application Revisions Output Example
  slug: amazon-codedeploy-batch-get-application-revisions-output-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get Applications Input Example
  slug: amazon-codedeploy-batch-get-applications-input-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get Applications Output Example
  slug: amazon-codedeploy-batch-get-applications-output-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Deployment Groups Input Example
  slug: amazon-codedeploy-batch-get-deployment-groups-input-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Deployment Groups Output Example
  slug: amazon-codedeploy-batch-get-deployment-groups-output-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Deployment Instances Input Example
  slug: amazon-codedeploy-batch-get-deployment-instances-input-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Deployment Instances Output Example
  slug: amazon-codedeploy-batch-get-deployment-instances-output-example
- key_count: 2
  name: Amazon CodeDeploy Batch Get Deployment Targets Input Example
  slug: amazon-codedeploy-batch-get-deployment-targets-input-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get Deployment Targets Output Example
  slug: amazon-codedeploy-batch-get-deployment-targets-output-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get Deployments Input Example
  slug: amazon-codedeploy-batch-get-deployments-input-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get Deployments Output Example
  slug: amazon-codedeploy-batch-get-deployments-output-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get On Premises Instances Input Example
  slug: amazon-codedeploy-batch-get-on-premises-instances-input-example
- key_count: 1
  name: Amazon CodeDeploy Batch Get On Premises Instances Output Example
  slug: amazon-codedeploy-batch-get-on-premises-instances-output-example
- key_count: 3
  name: Amazon CodeDeploy Blue Green Deployment Configuration Example
  slug: amazon-codedeploy-blue-green-deployment-configuration-example
- key_count: 2
  name: Amazon CodeDeploy Blue Instance Termination Option Example
  slug: amazon-codedeploy-blue-instance-termination-option-example
- key_count: 7
  name: Amazon CodeDeploy Cloud Formation Target Example
  slug: amazon-codedeploy-cloud-formation-target-example
- key_count: 2
  name: Amazon CodeDeploy Continue Deployment Input Example
  slug: amazon-codedeploy-continue-deployment-input-example
- key_count: 3
  name: Amazon CodeDeploy Create Application Input Example
  slug: amazon-codedeploy-create-application-input-example
- key_count: 1
  name: Amazon CodeDeploy Create Application Output Example
  slug: amazon-codedeploy-create-application-output-example
- key_count: 2
  name: Amazon CodeDeploy Create Application Request Example
  slug: amazon-codedeploy-create-application-request-example
- key_count: 1
  name: Amazon CodeDeploy Create Application Response Example
  slug: amazon-codedeploy-create-application-response-example
- key_count: 4
  name: Amazon CodeDeploy Create Deployment Config Input Example
  slug: amazon-codedeploy-create-deployment-config-input-example
- key_count: 1
  name: Amazon CodeDeploy Create Deployment Config Output Example
  slug: amazon-codedeploy-create-deployment-config-output-example
- key_count: 8
  name: Amazon CodeDeploy Create Deployment Group Input Example
  slug: amazon-codedeploy-create-deployment-group-input-example
- key_count: 1
  name: Amazon CodeDeploy Create Deployment Group Output Example
  slug: amazon-codedeploy-create-deployment-group-output-example
- key_count: 8
  name: Amazon CodeDeploy Create Deployment Input Example
  slug: amazon-codedeploy-create-deployment-input-example
- key_count: 1
  name: Amazon CodeDeploy Create Deployment Output Example
  slug: amazon-codedeploy-create-deployment-output-example
- key_count: 5
  name: Amazon CodeDeploy Create Deployment Request Example
  slug: amazon-codedeploy-create-deployment-request-example
- key_count: 1
  name: Amazon CodeDeploy Create Deployment Response Example
  slug: amazon-codedeploy-create-deployment-response-example
- key_count: 1
  name: Amazon CodeDeploy Delete Application Input Example
  slug: amazon-codedeploy-delete-application-input-example
- key_count: 1
  name: Amazon CodeDeploy Delete Deployment Config Input Example
  slug: amazon-codedeploy-delete-deployment-config-input-example
- key_count: 2
  name: Amazon CodeDeploy Delete Deployment Group Input Example
  slug: amazon-codedeploy-delete-deployment-group-input-example
- key_count: 1
  name: Amazon CodeDeploy Delete Deployment Group Output Example
  slug: amazon-codedeploy-delete-deployment-group-output-example
- key_count: 1
  name: Amazon CodeDeploy Delete Git Hub Account Token Input Example
  slug: amazon-codedeploy-delete-git-hub-account-token-input-example
- key_count: 1
  name: Amazon CodeDeploy Delete Git Hub Account Token Output Example
  slug: amazon-codedeploy-delete-git-hub-account-token-output-example
- key_count: 1
  name: Amazon CodeDeploy Delete Resources By External Id Input Example
  slug: amazon-codedeploy-delete-resources-by-external-id-input-example
- key_count: 0
  name: Amazon CodeDeploy Delete Resources By External Id Output Example
  slug: amazon-codedeploy-delete-resources-by-external-id-output-example
- key_count: 6
  name: Amazon CodeDeploy Deployment Config Info Example
  slug: amazon-codedeploy-deployment-config-info-example
- key_count: 1
  name: Amazon CodeDeploy Deployment Does Not Exist Exception Example
  slug: amazon-codedeploy-deployment-does-not-exist-exception-example
- key_count: 8
  name: Amazon CodeDeploy Deployment Group Info Example
  slug: amazon-codedeploy-deployment-group-info-example
- key_count: 8
  name: Amazon CodeDeploy Deployment Info Example
  slug: amazon-codedeploy-deployment-info-example
- key_count: 6
  name: Amazon CodeDeploy Deployment Overview Example
  slug: amazon-codedeploy-deployment-overview-example
- key_count: 2
  name: Amazon CodeDeploy Deployment Ready Option Example
  slug: amazon-codedeploy-deployment-ready-option-example
- key_count: 2
  name: Amazon CodeDeploy Deployment Style Example
  slug: amazon-codedeploy-deployment-style-example
- key_count: 5
  name: Amazon CodeDeploy Deployment Target Example
  slug: amazon-codedeploy-deployment-target-example
- key_count: 1
  name: Amazon CodeDeploy Deregister On Premises Instance Input Example
  slug: amazon-codedeploy-deregister-on-premises-instance-input-example
- key_count: 4
  name: Amazon CodeDeploy Diagnostics Example
  slug: amazon-codedeploy-diagnostics-example
- key_count: 3
  name: Amazon CodeDeploy Ec2 Tag Filter Example
  slug: amazon-codedeploy-ec2-tag-filter-example
- key_count: 1
  name: Amazon CodeDeploy Ec2 Tag Set Example
  slug: amazon-codedeploy-ec2-tag-set-example
- key_count: 2
  name: Amazon CodeDeploy Ecs Service Example
  slug: amazon-codedeploy-ecs-service-example
- key_count: 7
  name: Amazon CodeDeploy Ecs Target Example
  slug: amazon-codedeploy-ecs-target-example
- key_count: 8
  name: Amazon CodeDeploy Ecs Task Set Example
  slug: amazon-codedeploy-ecs-task-set-example
- key_count: 1
  name: Amazon CodeDeploy Elb Info Example
  slug: amazon-codedeploy-elb-info-example
- key_count: 2
  name: Amazon CodeDeploy Error Information Example
  slug: amazon-codedeploy-error-information-example
- key_count: 5
  name: Amazon CodeDeploy Generic Revision Info Example
  slug: amazon-codedeploy-generic-revision-info-example
- key_count: 1
  name: Amazon CodeDeploy Get Application Input Example
  slug: amazon-codedeploy-get-application-input-example
- key_count: 1
  name: Amazon CodeDeploy Get Application Output Example
  slug: amazon-codedeploy-get-application-output-example
- key_count: 1
  name: Amazon CodeDeploy Get Application Response Example
  slug: amazon-codedeploy-get-application-response-example
- key_count: 2
  name: Amazon CodeDeploy Get Application Revision Input Example
  slug: amazon-codedeploy-get-application-revision-input-example
- key_count: 3
  name: Amazon CodeDeploy Get Application Revision Output Example
  slug: amazon-codedeploy-get-application-revision-output-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Config Input Example
  slug: amazon-codedeploy-get-deployment-config-input-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Config Output Example
  slug: amazon-codedeploy-get-deployment-config-output-example
- key_count: 2
  name: Amazon CodeDeploy Get Deployment Group Input Example
  slug: amazon-codedeploy-get-deployment-group-input-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Group Output Example
  slug: amazon-codedeploy-get-deployment-group-output-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Input Example
  slug: amazon-codedeploy-get-deployment-input-example
- key_count: 2
  name: Amazon CodeDeploy Get Deployment Instance Input Example
  slug: amazon-codedeploy-get-deployment-instance-input-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Instance Output Example
  slug: amazon-codedeploy-get-deployment-instance-output-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Output Example
  slug: amazon-codedeploy-get-deployment-output-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Response Example
  slug: amazon-codedeploy-get-deployment-response-example
- key_count: 2
  name: Amazon CodeDeploy Get Deployment Target Input Example
  slug: amazon-codedeploy-get-deployment-target-input-example
- key_count: 1
  name: Amazon CodeDeploy Get Deployment Target Output Example
  slug: amazon-codedeploy-get-deployment-target-output-example
- key_count: 1
  name: Amazon CodeDeploy Get On Premises Instance Input Example
  slug: amazon-codedeploy-get-on-premises-instance-input-example
- key_count: 1
  name: Amazon CodeDeploy Get On Premises Instance Output Example
  slug: amazon-codedeploy-get-on-premises-instance-output-example
- key_count: 2
  name: Amazon CodeDeploy Git Hub Location Example
  slug: amazon-codedeploy-git-hub-location-example
- key_count: 1
  name: Amazon CodeDeploy Green Fleet Provisioning Option Example
  slug: amazon-codedeploy-green-fleet-provisioning-option-example
- key_count: 7
  name: Amazon CodeDeploy Instance Info Example
  slug: amazon-codedeploy-instance-info-example
- key_count: 6
  name: Amazon CodeDeploy Instance Summary Example
  slug: amazon-codedeploy-instance-summary-example
- key_count: 7
  name: Amazon CodeDeploy Instance Target Example
  slug: amazon-codedeploy-instance-target-example
- key_count: 1
  name: Amazon CodeDeploy Invalid Application Name Exception Example
  slug: amazon-codedeploy-invalid-application-name-exception-example
- key_count: 1
  name: Amazon CodeDeploy Invalid Deployment Group Name Exception Example
  slug: amazon-codedeploy-invalid-deployment-group-name-exception-example
- key_count: 1
  name: Amazon CodeDeploy Invalid Deployment Id Exception Example
  slug: amazon-codedeploy-invalid-deployment-id-exception-example
- key_count: 1
  name: Amazon CodeDeploy Invalid Next Token Exception Example
  slug: amazon-codedeploy-invalid-next-token-exception-example
- key_count: 5
  name: Amazon CodeDeploy Lambda Function Info Example
  slug: amazon-codedeploy-lambda-function-info-example
- key_count: 7
  name: Amazon CodeDeploy Lambda Target Example
  slug: amazon-codedeploy-lambda-target-example
- key_count: 4
  name: Amazon CodeDeploy Last Deployment Info Example
  slug: amazon-codedeploy-last-deployment-info-example
- key_count: 5
  name: Amazon CodeDeploy Lifecycle Event Example
  slug: amazon-codedeploy-lifecycle-event-example
- key_count: 7
  name: Amazon CodeDeploy List Application Revisions Input Example
  slug: amazon-codedeploy-list-application-revisions-input-example
- key_count: 2
  name: Amazon CodeDeploy List Application Revisions Output Example
  slug: amazon-codedeploy-list-application-revisions-output-example
- key_count: 1
  name: Amazon CodeDeploy List Applications Input Example
  slug: amazon-codedeploy-list-applications-input-example
- key_count: 2
  name: Amazon CodeDeploy List Applications Output Example
  slug: amazon-codedeploy-list-applications-output-example
- key_count: 2
  name: Amazon CodeDeploy List Applications Response Example
  slug: amazon-codedeploy-list-applications-response-example
- key_count: 1
  name: Amazon CodeDeploy List Deployment Configs Input Example
  slug: amazon-codedeploy-list-deployment-configs-input-example
- key_count: 2
  name: Amazon CodeDeploy List Deployment Configs Output Example
  slug: amazon-codedeploy-list-deployment-configs-output-example
- key_count: 2
  name: Amazon CodeDeploy List Deployment Groups Input Example
  slug: amazon-codedeploy-list-deployment-groups-input-example
- key_count: 3
  name: Amazon CodeDeploy List Deployment Groups Output Example
  slug: amazon-codedeploy-list-deployment-groups-output-example
- key_count: 4
  name: Amazon CodeDeploy List Deployment Instances Input Example
  slug: amazon-codedeploy-list-deployment-instances-input-example
- key_count: 2
  name: Amazon CodeDeploy List Deployment Instances Output Example
  slug: amazon-codedeploy-list-deployment-instances-output-example
- key_count: 3
  name: Amazon CodeDeploy List Deployment Targets Input Example
  slug: amazon-codedeploy-list-deployment-targets-input-example
- key_count: 2
  name: Amazon CodeDeploy List Deployment Targets Output Example
  slug: amazon-codedeploy-list-deployment-targets-output-example
- key_count: 6
  name: Amazon CodeDeploy List Deployments Input Example
  slug: amazon-codedeploy-list-deployments-input-example
- key_count: 2
  name: Amazon CodeDeploy List Deployments Output Example
  slug: amazon-codedeploy-list-deployments-output-example
- key_count: 2
  name: Amazon CodeDeploy List Deployments Response Example
  slug: amazon-codedeploy-list-deployments-response-example
- key_count: 1
  name: Amazon CodeDeploy List Git Hub Account Token Names Input Example
  slug: amazon-codedeploy-list-git-hub-account-token-names-input-example
- key_count: 2
  name: Amazon CodeDeploy List Git Hub Account Token Names Output Example
  slug: amazon-codedeploy-list-git-hub-account-token-names-output-example
- key_count: 3
  name: Amazon CodeDeploy List On Premises Instances Input Example
  slug: amazon-codedeploy-list-on-premises-instances-input-example
- key_count: 2
  name: Amazon CodeDeploy List On Premises Instances Output Example
  slug: amazon-codedeploy-list-on-premises-instances-output-example
- key_count: 2
  name: Amazon CodeDeploy List Tags For Resource Input Example
  slug: amazon-codedeploy-list-tags-for-resource-input-example
- key_count: 2
  name: Amazon CodeDeploy List Tags For Resource Output Example
  slug: amazon-codedeploy-list-tags-for-resource-output-example
- key_count: 3
  name: Amazon CodeDeploy Load Balancer Info Example
  slug: amazon-codedeploy-load-balancer-info-example
- key_count: 2
  name: Amazon CodeDeploy Minimum Healthy Hosts Example
  slug: amazon-codedeploy-minimum-healthy-hosts-example
- key_count: 1
  name: Amazon CodeDeploy On Premises Tag Set Example
  slug: amazon-codedeploy-on-premises-tag-set-example
- key_count: 3
  name: Amazon CodeDeploy Put Lifecycle Event Hook Execution Status Input Example
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-input-example
- key_count: 1
  name: Amazon CodeDeploy Put Lifecycle Event Hook Execution Status Output Example
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-output-example
- key_count: 2
  name: Amazon CodeDeploy Raw String Example
  slug: amazon-codedeploy-raw-string-example
- key_count: 3
  name: Amazon CodeDeploy Register Application Revision Input Example
  slug: amazon-codedeploy-register-application-revision-input-example
- key_count: 3
  name: Amazon CodeDeploy Register On Premises Instance Input Example
  slug: amazon-codedeploy-register-on-premises-instance-input-example
- key_count: 2
  name: Amazon CodeDeploy Related Deployments Example
  slug: amazon-codedeploy-related-deployments-example
- key_count: 2
  name: Amazon CodeDeploy Remove Tags From On Premises Instances Input Example
  slug: amazon-codedeploy-remove-tags-from-on-premises-instances-input-example
- key_count: 2
  name: Amazon CodeDeploy Revision Info Example
  slug: amazon-codedeploy-revision-info-example
- key_count: 5
  name: Amazon CodeDeploy Revision Location Example
  slug: amazon-codedeploy-revision-location-example
- key_count: 3
  name: Amazon CodeDeploy Rollback Info Example
  slug: amazon-codedeploy-rollback-info-example
- key_count: 5
  name: Amazon CodeDeploy S3 Location Example
  slug: amazon-codedeploy-s3-location-example
- key_count: 1
  name: Amazon CodeDeploy Skip Wait Time For Instance Termination Input Example
  slug: amazon-codedeploy-skip-wait-time-for-instance-termination-input-example
- key_count: 2
  name: Amazon CodeDeploy Stop Deployment Input Example
  slug: amazon-codedeploy-stop-deployment-input-example
- key_count: 2
  name: Amazon CodeDeploy Stop Deployment Output Example
  slug: amazon-codedeploy-stop-deployment-output-example
- key_count: 2
  name: Amazon CodeDeploy Tag Example
  slug: amazon-codedeploy-tag-example
- key_count: 3
  name: Amazon CodeDeploy Tag Filter Example
  slug: amazon-codedeploy-tag-filter-example
- key_count: 2
  name: Amazon CodeDeploy Tag Resource Input Example
  slug: amazon-codedeploy-tag-resource-input-example
- key_count: 0
  name: Amazon CodeDeploy Tag Resource Output Example
  slug: amazon-codedeploy-tag-resource-output-example
- key_count: 0
  name: Amazon CodeDeploy Target Filters Example
  slug: amazon-codedeploy-target-filters-example
- key_count: 1
  name: Amazon CodeDeploy Target Group Info Example
  slug: amazon-codedeploy-target-group-info-example
- key_count: 3
  name: Amazon CodeDeploy Target Group Pair Info Example
  slug: amazon-codedeploy-target-group-pair-info-example
- key_count: 3
  name: Amazon CodeDeploy Target Instances Example
  slug: amazon-codedeploy-target-instances-example
- key_count: 2
  name: Amazon CodeDeploy Time Based Canary Example
  slug: amazon-codedeploy-time-based-canary-example
- key_count: 2
  name: Amazon CodeDeploy Time Based Linear Example
  slug: amazon-codedeploy-time-based-linear-example
- key_count: 2
  name: Amazon CodeDeploy Time Range Example
  slug: amazon-codedeploy-time-range-example
- key_count: 1
  name: Amazon CodeDeploy Traffic Route Example
  slug: amazon-codedeploy-traffic-route-example
- key_count: 3
  name: Amazon CodeDeploy Traffic Routing Config Example
  slug: amazon-codedeploy-traffic-routing-config-example
- key_count: 3
  name: Amazon CodeDeploy Trigger Config Example
  slug: amazon-codedeploy-trigger-config-example
- key_count: 2
  name: Amazon CodeDeploy Untag Resource Input Example
  slug: amazon-codedeploy-untag-resource-input-example
- key_count: 0
  name: Amazon CodeDeploy Untag Resource Output Example
  slug: amazon-codedeploy-untag-resource-output-example
- key_count: 2
  name: Amazon CodeDeploy Update Application Input Example
  slug: amazon-codedeploy-update-application-input-example
- key_count: 8
  name: Amazon CodeDeploy Update Deployment Group Input Example
  slug: amazon-codedeploy-update-deployment-group-input-example
- key_count: 1
  name: Amazon CodeDeploy Update Deployment Group Output Example
  slug: amazon-codedeploy-update-deployment-group-output-example
features:
- description: Support for in-place, blue/green, and canary deployment strategies across EC2, Lambda, ECS, and on-premises targets to minimize downtime and risk.
  name: Multiple Deployment Strategies
- description: Automatically roll back deployments if a specified number of instances fail health checks or if CloudWatch alarms are triggered during deployment.
  name: Automated Rollbacks
- description: Define custom lifecycle event hooks (BeforeInstall, AfterInstall, ApplicationStart, etc.) using scripts or Lambda functions for fine-grained deployment control.
  name: Deployment Lifecycle Hooks
- description: Implement canary and linear traffic shifting for Lambda function updates and ECS service deployments with configurable traffic weights and bake times.
  name: Traffic Shifting for Lambda and ECS
- description: Organize deployment targets using deployment groups with EC2 instance tags, Auto Scaling groups, ECS clusters, or on-premises instance tags.
  name: Deployment Groups
- description: Install the CodeDeploy agent on EC2 or on-premises instances to enable deployment target registration and lifecycle hook execution.
  name: CodeDeploy Agent
- description: Integrate with Application Load Balancers and Network Load Balancers for blue/green deployments that shift traffic between original and replacement instances.
  name: Integration with AWS Load Balancers
finops:
- has_sources: true
  method: derived
  name: Amazon CodeDeploy Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-codedeploy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-codedeploy.png
integrations:
- description: Use CodeDeploy as the deployment stage in CodePipeline CD pipelines.
  name: AWS CodePipeline
- description: Trigger CodeDeploy deployments from build artifacts produced by CodeBuild.
  name: AWS CodeBuild
- description: Deploy Lambda function updates with traffic shifting strategies.
  name: AWS Lambda
- description: Deploy ECS service updates with blue/green deployments.
  name: Amazon ECS
- description: Trigger automatic rollbacks based on CloudWatch alarm states.
  name: AWS CloudWatch
- description: Integrate with ALB and NLB for blue/green traffic shifting.
  name: Elastic Load Balancing
- description: Deploy to Auto Scaling groups with automatic instance health checking.
  name: Amazon EC2 Auto Scaling
- description: Use SSM Run Command and State Manager for deployment automation.
  name: AWS Systems Manager
- description: Deploy application revisions stored in GitHub repositories.
  name: GitHub
- description: Store and retrieve application deployment bundles from S3.
  name: Amazon S3
json_schemas:
- name: AddTagsToOnPremisesInstancesInput
  property_count: 2
  slug: amazon-codedeploy-add-tags-to-on-premises-instances-input
- name: AdditionalDeploymentStatusInfo
  property_count: 0
  slug: amazon-codedeploy-additional-deployment-status-info
- name: AlarmConfiguration
  property_count: 3
  slug: amazon-codedeploy-alarm-configuration
- name: AlarmList
  property_count: 0
  slug: amazon-codedeploy-alarm-list
- name: AlarmName
  property_count: 0
  slug: amazon-codedeploy-alarm-name
- name: Alarm
  property_count: 1
  slug: amazon-codedeploy-alarm
- name: AlarmsLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-alarms-limit-exceeded-exception
- name: AppSpecContent
  property_count: 2
  slug: amazon-codedeploy-app-spec-content
- name: ApplicationAlreadyExistsException
  property_count: 1
  slug: amazon-codedeploy-application-already-exists-exception
- name: ApplicationDoesNotExistException
  property_count: 1
  slug: amazon-codedeploy-application-does-not-exist-exception
- name: ApplicationId
  property_count: 0
  slug: amazon-codedeploy-application-id
- name: ApplicationInfo
  property_count: 6
  slug: amazon-codedeploy-application-info
- name: ApplicationLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-application-limit-exceeded-exception
- name: ApplicationNameRequiredException
  property_count: 0
  slug: amazon-codedeploy-application-name-required-exception
- name: ApplicationName
  property_count: 0
  slug: amazon-codedeploy-application-name
- name: ApplicationRevisionSortBy
  property_count: 0
  slug: amazon-codedeploy-application-revision-sort-by
- name: ApplicationsInfoList
  property_count: 0
  slug: amazon-codedeploy-applications-info-list
- name: ApplicationsList
  property_count: 0
  slug: amazon-codedeploy-applications-list
- name: ArnNotSupportedException
  property_count: 0
  slug: amazon-codedeploy-arn-not-supported-exception
- name: Arn
  property_count: 0
  slug: amazon-codedeploy-arn
- name: AutoRollbackConfiguration
  property_count: 2
  slug: amazon-codedeploy-auto-rollback-configuration
- name: AutoRollbackEvent
  property_count: 0
  slug: amazon-codedeploy-auto-rollback-event
- name: AutoRollbackEventsList
  property_count: 0
  slug: amazon-codedeploy-auto-rollback-events-list
- name: AutoScalingGroupHook
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-hook
- name: AutoScalingGroupList
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-list
- name: AutoScalingGroupNameList
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-name-list
- name: AutoScalingGroupName
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-name
- name: AutoScalingGroup
  property_count: 2
  slug: amazon-codedeploy-auto-scaling-group
- name: BatchGetApplicationRevisionsInput
  property_count: 2
  slug: amazon-codedeploy-batch-get-application-revisions-input
- name: BatchGetApplicationRevisionsOutput
  property_count: 3
  slug: amazon-codedeploy-batch-get-application-revisions-output
- name: BatchGetApplicationsInput
  property_count: 1
  slug: amazon-codedeploy-batch-get-applications-input
- name: BatchGetApplicationsOutput
  property_count: 1
  slug: amazon-codedeploy-batch-get-applications-output
- name: BatchGetDeploymentGroupsInput
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-groups-input
- name: BatchGetDeploymentGroupsOutput
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-groups-output
- name: BatchGetDeploymentInstancesInput
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-instances-input
- name: BatchGetDeploymentInstancesOutput
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-instances-output
- name: BatchGetDeploymentTargetsInput
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-targets-input
- name: BatchGetDeploymentTargetsOutput
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployment-targets-output
- name: BatchGetDeploymentsInput
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployments-input
- name: BatchGetDeploymentsOutput
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployments-output
- name: BatchGetOnPremisesInstancesInput
  property_count: 1
  slug: amazon-codedeploy-batch-get-on-premises-instances-input
- name: BatchGetOnPremisesInstancesOutput
  property_count: 1
  slug: amazon-codedeploy-batch-get-on-premises-instances-output
- name: BatchLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-batch-limit-exceeded-exception
- name: BlueGreenDeploymentConfiguration
  property_count: 3
  slug: amazon-codedeploy-blue-green-deployment-configuration
- name: BlueInstanceTerminationOption
  property_count: 2
  slug: amazon-codedeploy-blue-instance-termination-option
- name: Boolean
  property_count: 0
  slug: amazon-codedeploy-boolean
- name: BucketNameFilterRequiredException
  property_count: 0
  slug: amazon-codedeploy-bucket-name-filter-required-exception
- name: BundleType
  property_count: 0
  slug: amazon-codedeploy-bundle-type
- name: CloudFormationResourceType
  property_count: 0
  slug: amazon-codedeploy-cloud-formation-resource-type
- name: CloudFormationTarget
  property_count: 7
  slug: amazon-codedeploy-cloud-formation-target
- name: CommitId
  property_count: 0
  slug: amazon-codedeploy-commit-id
- name: ComputePlatform
  property_count: 0
  slug: amazon-codedeploy-compute-platform
- name: ContinueDeploymentInput
  property_count: 2
  slug: amazon-codedeploy-continue-deployment-input
- name: CreateApplicationInput
  property_count: 3
  slug: amazon-codedeploy-create-application-input
- name: CreateApplicationOutput
  property_count: 1
  slug: amazon-codedeploy-create-application-output
- name: CreateApplicationRequest
  property_count: 2
  slug: amazon-codedeploy-create-application-request
- name: CreateApplicationResponse
  property_count: 1
  slug: amazon-codedeploy-create-application-response
- name: CreateDeploymentConfigInput
  property_count: 4
  slug: amazon-codedeploy-create-deployment-config-input
- name: CreateDeploymentConfigOutput
  property_count: 1
  slug: amazon-codedeploy-create-deployment-config-output
- name: CreateDeploymentGroupInput
  property_count: 18
  slug: amazon-codedeploy-create-deployment-group-input
- name: CreateDeploymentGroupOutput
  property_count: 1
  slug: amazon-codedeploy-create-deployment-group-output
- name: CreateDeploymentInput
  property_count: 11
  slug: amazon-codedeploy-create-deployment-input
- name: CreateDeploymentOutput
  property_count: 1
  slug: amazon-codedeploy-create-deployment-output
- name: CreateDeploymentRequest
  property_count: 5
  slug: amazon-codedeploy-create-deployment-request
- name: CreateDeploymentResponse
  property_count: 1
  slug: amazon-codedeploy-create-deployment-response
- name: DeleteApplicationInput
  property_count: 1
  slug: amazon-codedeploy-delete-application-input
- name: DeleteDeploymentConfigInput
  property_count: 1
  slug: amazon-codedeploy-delete-deployment-config-input
- name: DeleteDeploymentGroupInput
  property_count: 2
  slug: amazon-codedeploy-delete-deployment-group-input
- name: DeleteDeploymentGroupOutput
  property_count: 1
  slug: amazon-codedeploy-delete-deployment-group-output
- name: DeleteGitHubAccountTokenInput
  property_count: 1
  slug: amazon-codedeploy-delete-git-hub-account-token-input
- name: DeleteGitHubAccountTokenOutput
  property_count: 1
  slug: amazon-codedeploy-delete-git-hub-account-token-output
- name: DeleteResourcesByExternalIdInput
  property_count: 1
  slug: amazon-codedeploy-delete-resources-by-external-id-input
- name: DeleteResourcesByExternalIdOutput
  property_count: 0
  slug: amazon-codedeploy-delete-resources-by-external-id-output
- name: DeploymentAlreadyCompletedException
  property_count: 0
  slug: amazon-codedeploy-deployment-already-completed-exception
- name: DeploymentConfigAlreadyExistsException
  property_count: 0
  slug: amazon-codedeploy-deployment-config-already-exists-exception
- name: DeploymentConfigDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-deployment-config-does-not-exist-exception
- name: DeploymentConfigId
  property_count: 0
  slug: amazon-codedeploy-deployment-config-id
- name: DeploymentConfigInUseException
  property_count: 0
  slug: amazon-codedeploy-deployment-config-in-use-exception
- name: DeploymentConfigInfo
  property_count: 6
  slug: amazon-codedeploy-deployment-config-info
- name: DeploymentConfigLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-deployment-config-limit-exceeded-exception
- name: DeploymentConfigNameRequiredException
  property_count: 0
  slug: amazon-codedeploy-deployment-config-name-required-exception
- name: DeploymentConfigName
  property_count: 0
  slug: amazon-codedeploy-deployment-config-name
- name: DeploymentConfigsList
  property_count: 0
  slug: amazon-codedeploy-deployment-configs-list
- name: DeploymentCreator
  property_count: 0
  slug: amazon-codedeploy-deployment-creator
- name: DeploymentDoesNotExistException
  property_count: 1
  slug: amazon-codedeploy-deployment-does-not-exist-exception
- name: DeploymentGroupAlreadyExistsException
  property_count: 0
  slug: amazon-codedeploy-deployment-group-already-exists-exception
- name: DeploymentGroupDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-deployment-group-does-not-exist-exception
- name: DeploymentGroupId
  property_count: 0
  slug: amazon-codedeploy-deployment-group-id
- name: DeploymentGroupInfoList
  property_count: 0
  slug: amazon-codedeploy-deployment-group-info-list
- name: DeploymentGroupInfo
  property_count: 22
  slug: amazon-codedeploy-deployment-group-info
- name: DeploymentGroupLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-deployment-group-limit-exceeded-exception
- name: DeploymentGroupNameRequiredException
  property_count: 0
  slug: amazon-codedeploy-deployment-group-name-required-exception
- name: DeploymentGroupName
  property_count: 0
  slug: amazon-codedeploy-deployment-group-name
- name: DeploymentGroupsList
  property_count: 0
  slug: amazon-codedeploy-deployment-groups-list
- name: DeploymentIdRequiredException
  property_count: 0
  slug: amazon-codedeploy-deployment-id-required-exception
- name: DeploymentId
  property_count: 0
  slug: amazon-codedeploy-deployment-id
- name: DeploymentInfo
  property_count: 30
  slug: amazon-codedeploy-deployment-info
- name: DeploymentIsNotInReadyStateException
  property_count: 0
  slug: amazon-codedeploy-deployment-is-not-in-ready-state-exception
- name: DeploymentLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-deployment-limit-exceeded-exception
- name: DeploymentNotStartedException
  property_count: 0
  slug: amazon-codedeploy-deployment-not-started-exception
- name: DeploymentOption
  property_count: 0
  slug: amazon-codedeploy-deployment-option
- name: DeploymentOverview
  property_count: 6
  slug: amazon-codedeploy-deployment-overview
- name: DeploymentReadyAction
  property_count: 0
  slug: amazon-codedeploy-deployment-ready-action
- name: DeploymentReadyOption
  property_count: 2
  slug: amazon-codedeploy-deployment-ready-option
- name: Amazon CodeDeploy Deployment
  property_count: 13
  slug: amazon-codedeploy-deployment
- name: DeploymentStatusList
  property_count: 0
  slug: amazon-codedeploy-deployment-status-list
- name: DeploymentStatusMessageList
  property_count: 0
  slug: amazon-codedeploy-deployment-status-message-list
- name: DeploymentStatus
  property_count: 0
  slug: amazon-codedeploy-deployment-status
- name: DeploymentStyle
  property_count: 2
  slug: amazon-codedeploy-deployment-style
- name: DeploymentTargetDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-deployment-target-does-not-exist-exception
- name: DeploymentTargetIdRequiredException
  property_count: 0
  slug: amazon-codedeploy-deployment-target-id-required-exception
- name: DeploymentTargetList
  property_count: 0
  slug: amazon-codedeploy-deployment-target-list
- name: DeploymentTargetListSizeExceededException
  property_count: 0
  slug: amazon-codedeploy-deployment-target-list-size-exceeded-exception
- name: DeploymentTarget
  property_count: 5
  slug: amazon-codedeploy-deployment-target
- name: DeploymentTargetType
  property_count: 0
  slug: amazon-codedeploy-deployment-target-type
- name: DeploymentType
  property_count: 0
  slug: amazon-codedeploy-deployment-type
- name: DeploymentWaitType
  property_count: 0
  slug: amazon-codedeploy-deployment-wait-type
- name: DeploymentsInfoList
  property_count: 0
  slug: amazon-codedeploy-deployments-info-list
- name: DeploymentsList
  property_count: 0
  slug: amazon-codedeploy-deployments-list
- name: DeregisterOnPremisesInstanceInput
  property_count: 1
  slug: amazon-codedeploy-deregister-on-premises-instance-input
- name: Description
  property_count: 0
  slug: amazon-codedeploy-description
- name: DescriptionTooLongException
  property_count: 0
  slug: amazon-codedeploy-description-too-long-exception
- name: Diagnostics
  property_count: 4
  slug: amazon-codedeploy-diagnostics
- name: Duration
  property_count: 0
  slug: amazon-codedeploy-duration
- name: ETag
  property_count: 0
  slug: amazon-codedeploy-e-tag
- name: EC2TagFilterList
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-filter-list
- name: EC2TagFilter
  property_count: 3
  slug: amazon-codedeploy-ec2-tag-filter
- name: EC2TagFilterType
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-filter-type
- name: EC2TagSetList
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-set-list
- name: EC2TagSet
  property_count: 1
  slug: amazon-codedeploy-ec2-tag-set
- name: ECSClusterName
  property_count: 0
  slug: amazon-codedeploy-ecs-cluster-name
- name: ECSServiceList
  property_count: 0
  slug: amazon-codedeploy-ecs-service-list
- name: ECSServiceMappingLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-ecs-service-mapping-limit-exceeded-exception
- name: ECSServiceName
  property_count: 0
  slug: amazon-codedeploy-ecs-service-name
- name: ECSService
  property_count: 2
  slug: amazon-codedeploy-ecs-service
- name: ECSTarget
  property_count: 7
  slug: amazon-codedeploy-ecs-target
- name: ECSTaskSetCount
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-count
- name: ECSTaskSetIdentifier
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-identifier
- name: ECSTaskSetList
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-list
- name: ECSTaskSet
  property_count: 8
  slug: amazon-codedeploy-ecs-task-set
- name: ECSTaskSetStatus
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-status
- name: ELBInfoList
  property_count: 0
  slug: amazon-codedeploy-elb-info-list
- name: ELBInfo
  property_count: 1
  slug: amazon-codedeploy-elb-info
- name: ELBName
  property_count: 0
  slug: amazon-codedeploy-elb-name
- name: ErrorCode
  property_count: 0
  slug: amazon-codedeploy-error-code
- name: ErrorInformation
  property_count: 2
  slug: amazon-codedeploy-error-information
- name: ErrorMessage
  property_count: 0
  slug: amazon-codedeploy-error-message
- name: ExternalId
  property_count: 0
  slug: amazon-codedeploy-external-id
- name: FileExistsBehavior
  property_count: 0
  slug: amazon-codedeploy-file-exists-behavior
- name: FilterValueList
  property_count: 0
  slug: amazon-codedeploy-filter-value-list
- name: FilterValue
  property_count: 0
  slug: amazon-codedeploy-filter-value
- name: GenericRevisionInfo
  property_count: 5
  slug: amazon-codedeploy-generic-revision-info
- name: GetApplicationInput
  property_count: 1
  slug: amazon-codedeploy-get-application-input
- name: GetApplicationOutput
  property_count: 1
  slug: amazon-codedeploy-get-application-output
- name: GetApplicationResponse
  property_count: 1
  slug: amazon-codedeploy-get-application-response
- name: GetApplicationRevisionInput
  property_count: 2
  slug: amazon-codedeploy-get-application-revision-input
- name: GetApplicationRevisionOutput
  property_count: 3
  slug: amazon-codedeploy-get-application-revision-output
- name: GetDeploymentConfigInput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-config-input
- name: GetDeploymentConfigOutput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-config-output
- name: GetDeploymentGroupInput
  property_count: 2
  slug: amazon-codedeploy-get-deployment-group-input
- name: GetDeploymentGroupOutput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-group-output
- name: GetDeploymentInput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-input
- name: GetDeploymentInstanceInput
  property_count: 2
  slug: amazon-codedeploy-get-deployment-instance-input
- name: GetDeploymentInstanceOutput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-instance-output
- name: GetDeploymentOutput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-output
- name: GetDeploymentResponse
  property_count: 1
  slug: amazon-codedeploy-get-deployment-response
- name: GetDeploymentTargetInput
  property_count: 2
  slug: amazon-codedeploy-get-deployment-target-input
- name: GetDeploymentTargetOutput
  property_count: 1
  slug: amazon-codedeploy-get-deployment-target-output
- name: GetOnPremisesInstanceInput
  property_count: 1
  slug: amazon-codedeploy-get-on-premises-instance-input
- name: GetOnPremisesInstanceOutput
  property_count: 1
  slug: amazon-codedeploy-get-on-premises-instance-output
- name: GitHubAccountTokenDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-does-not-exist-exception
- name: GitHubAccountTokenNameList
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name-list
- name: GitHubAccountTokenNameRequiredException
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name-required-exception
- name: GitHubAccountTokenName
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name
- name: GitHubLocation
  property_count: 2
  slug: amazon-codedeploy-git-hub-location
- name: GreenFleetProvisioningAction
  property_count: 0
  slug: amazon-codedeploy-green-fleet-provisioning-action
- name: GreenFleetProvisioningOption
  property_count: 1
  slug: amazon-codedeploy-green-fleet-provisioning-option
- name: IamArnRequiredException
  property_count: 0
  slug: amazon-codedeploy-iam-arn-required-exception
- name: IamSessionArnAlreadyRegisteredException
  property_count: 0
  slug: amazon-codedeploy-iam-session-arn-already-registered-exception
- name: IamSessionArn
  property_count: 0
  slug: amazon-codedeploy-iam-session-arn
- name: IamUserArnAlreadyRegisteredException
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn-already-registered-exception
- name: IamUserArnRequiredException
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn-required-exception
- name: IamUserArn
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn
- name: InstanceAction
  property_count: 0
  slug: amazon-codedeploy-instance-action
- name: InstanceArn
  property_count: 0
  slug: amazon-codedeploy-instance-arn
- name: InstanceCount
  property_count: 0
  slug: amazon-codedeploy-instance-count
- name: InstanceDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-instance-does-not-exist-exception
- name: InstanceIdRequiredException
  property_count: 0
  slug: amazon-codedeploy-instance-id-required-exception
- name: InstanceId
  property_count: 0
  slug: amazon-codedeploy-instance-id
- name: InstanceInfoList
  property_count: 0
  slug: amazon-codedeploy-instance-info-list
- name: InstanceInfo
  property_count: 7
  slug: amazon-codedeploy-instance-info
- name: InstanceLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-instance-limit-exceeded-exception
- name: InstanceNameAlreadyRegisteredException
  property_count: 0
  slug: amazon-codedeploy-instance-name-already-registered-exception
- name: InstanceNameList
  property_count: 0
  slug: amazon-codedeploy-instance-name-list
- name: InstanceNameRequiredException
  property_count: 0
  slug: amazon-codedeploy-instance-name-required-exception
- name: InstanceName
  property_count: 0
  slug: amazon-codedeploy-instance-name
- name: InstanceNotRegisteredException
  property_count: 0
  slug: amazon-codedeploy-instance-not-registered-exception
- name: InstanceStatusList
  property_count: 0
  slug: amazon-codedeploy-instance-status-list
- name: InstanceStatus
  property_count: 0
  slug: amazon-codedeploy-instance-status
- name: InstanceSummaryList
  property_count: 0
  slug: amazon-codedeploy-instance-summary-list
- name: InstanceSummary
  property_count: 6
  slug: amazon-codedeploy-instance-summary
- name: InstanceTarget
  property_count: 7
  slug: amazon-codedeploy-instance-target
- name: InstanceTypeList
  property_count: 0
  slug: amazon-codedeploy-instance-type-list
- name: InstanceType
  property_count: 0
  slug: amazon-codedeploy-instance-type
- name: InstancesList
  property_count: 0
  slug: amazon-codedeploy-instances-list
- name: InvalidAlarmConfigException
  property_count: 0
  slug: amazon-codedeploy-invalid-alarm-config-exception
- name: InvalidApplicationNameException
  property_count: 1
  slug: amazon-codedeploy-invalid-application-name-exception
- name: InvalidArnException
  property_count: 0
  slug: amazon-codedeploy-invalid-arn-exception
- name: InvalidAutoRollbackConfigException
  property_count: 0
  slug: amazon-codedeploy-invalid-auto-rollback-config-exception
- name: InvalidAutoScalingGroupException
  property_count: 0
  slug: amazon-codedeploy-invalid-auto-scaling-group-exception
- name: InvalidBlueGreenDeploymentConfigurationException
  property_count: 0
  slug: amazon-codedeploy-invalid-blue-green-deployment-configuration-exception
- name: InvalidBucketNameFilterException
  property_count: 0
  slug: amazon-codedeploy-invalid-bucket-name-filter-exception
- name: InvalidComputePlatformException
  property_count: 0
  slug: amazon-codedeploy-invalid-compute-platform-exception
- name: InvalidDeployedStateFilterException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployed-state-filter-exception
- name: InvalidDeploymentConfigNameException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-config-name-exception
- name: InvalidDeploymentGroupNameException
  property_count: 1
  slug: amazon-codedeploy-invalid-deployment-group-name-exception
- name: InvalidDeploymentIdException
  property_count: 1
  slug: amazon-codedeploy-invalid-deployment-id-exception
- name: InvalidDeploymentInstanceTypeException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-instance-type-exception
- name: InvalidDeploymentStatusException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-status-exception
- name: InvalidDeploymentStyleException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-style-exception
- name: InvalidDeploymentTargetIdException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-target-id-exception
- name: InvalidDeploymentWaitTypeException
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-wait-type-exception
- name: InvalidEC2TagCombinationException
  property_count: 0
  slug: amazon-codedeploy-invalid-ec2-tag-combination-exception
- name: InvalidEC2TagException
  property_count: 0
  slug: amazon-codedeploy-invalid-ec2-tag-exception
- name: InvalidECSServiceException
  property_count: 0
  slug: amazon-codedeploy-invalid-ecs-service-exception
- name: InvalidExternalIdException
  property_count: 0
  slug: amazon-codedeploy-invalid-external-id-exception
- name: InvalidFileExistsBehaviorException
  property_count: 0
  slug: amazon-codedeploy-invalid-file-exists-behavior-exception
- name: InvalidGitHubAccountTokenException
  property_count: 0
  slug: amazon-codedeploy-invalid-git-hub-account-token-exception
- name: InvalidGitHubAccountTokenNameException
  property_count: 0
  slug: amazon-codedeploy-invalid-git-hub-account-token-name-exception
- name: InvalidIamSessionArnException
  property_count: 0
  slug: amazon-codedeploy-invalid-iam-session-arn-exception
- name: InvalidIamUserArnException
  property_count: 0
  slug: amazon-codedeploy-invalid-iam-user-arn-exception
- name: InvalidIgnoreApplicationStopFailuresValueException
  property_count: 0
  slug: amazon-codedeploy-invalid-ignore-application-stop-failures-value-exception
- name: InvalidInstanceNameException
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-name-exception
- name: InvalidInstanceStatusException
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-status-exception
- name: InvalidInstanceTypeException
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-type-exception
- name: InvalidKeyPrefixFilterException
  property_count: 0
  slug: amazon-codedeploy-invalid-key-prefix-filter-exception
- name: InvalidLifecycleEventHookExecutionIdException
  property_count: 0
  slug: amazon-codedeploy-invalid-lifecycle-event-hook-execution-id-exception
- name: InvalidLifecycleEventHookExecutionStatusException
  property_count: 0
  slug: amazon-codedeploy-invalid-lifecycle-event-hook-execution-status-exception
- name: InvalidLoadBalancerInfoException
  property_count: 0
  slug: amazon-codedeploy-invalid-load-balancer-info-exception
- name: InvalidMinimumHealthyHostValueException
  property_count: 0
  slug: amazon-codedeploy-invalid-minimum-healthy-host-value-exception
- name: InvalidNextTokenException
  property_count: 1
  slug: amazon-codedeploy-invalid-next-token-exception
- name: InvalidOnPremisesTagCombinationException
  property_count: 0
  slug: amazon-codedeploy-invalid-on-premises-tag-combination-exception
- name: InvalidOperationException
  property_count: 0
  slug: amazon-codedeploy-invalid-operation-exception
- name: InvalidRegistrationStatusException
  property_count: 0
  slug: amazon-codedeploy-invalid-registration-status-exception
- name: InvalidRevisionException
  property_count: 0
  slug: amazon-codedeploy-invalid-revision-exception
- name: InvalidRoleException
  property_count: 0
  slug: amazon-codedeploy-invalid-role-exception
- name: InvalidSortByException
  property_count: 0
  slug: amazon-codedeploy-invalid-sort-by-exception
- name: InvalidSortOrderException
  property_count: 0
  slug: amazon-codedeploy-invalid-sort-order-exception
- name: InvalidTagException
  property_count: 0
  slug: amazon-codedeploy-invalid-tag-exception
- name: InvalidTagFilterException
  property_count: 0
  slug: amazon-codedeploy-invalid-tag-filter-exception
- name: InvalidTagsToAddException
  property_count: 0
  slug: amazon-codedeploy-invalid-tags-to-add-exception
- name: InvalidTargetFilterNameException
  property_count: 0
  slug: amazon-codedeploy-invalid-target-filter-name-exception
- name: InvalidTargetGroupPairException
  property_count: 0
  slug: amazon-codedeploy-invalid-target-group-pair-exception
- name: InvalidTargetInstancesException
  property_count: 0
  slug: amazon-codedeploy-invalid-target-instances-exception
- name: InvalidTimeRangeException
  property_count: 0
  slug: amazon-codedeploy-invalid-time-range-exception
- name: InvalidTrafficRoutingConfigurationException
  property_count: 0
  slug: amazon-codedeploy-invalid-traffic-routing-configuration-exception
- name: InvalidTriggerConfigException
  property_count: 0
  slug: amazon-codedeploy-invalid-trigger-config-exception
- name: InvalidUpdateOutdatedInstancesOnlyValueException
  property_count: 0
  slug: amazon-codedeploy-invalid-update-outdated-instances-only-value-exception
- name: Key
  property_count: 0
  slug: amazon-codedeploy-key
- name: LambdaFunctionAlias
  property_count: 0
  slug: amazon-codedeploy-lambda-function-alias
- name: LambdaFunctionInfo
  property_count: 5
  slug: amazon-codedeploy-lambda-function-info
- name: LambdaFunctionName
  property_count: 0
  slug: amazon-codedeploy-lambda-function-name
- name: LambdaTarget
  property_count: 7
  slug: amazon-codedeploy-lambda-target
- name: LastDeploymentInfo
  property_count: 4
  slug: amazon-codedeploy-last-deployment-info
- name: LifecycleErrorCode
  property_count: 0
  slug: amazon-codedeploy-lifecycle-error-code
- name: LifecycleEventAlreadyCompletedException
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-already-completed-exception
- name: LifecycleEventHookExecutionId
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-hook-execution-id
- name: LifecycleEventList
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-list
- name: LifecycleEventName
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-name
- name: LifecycleEvent
  property_count: 5
  slug: amazon-codedeploy-lifecycle-event
- name: LifecycleEventStatus
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-status
- name: LifecycleHookLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-lifecycle-hook-limit-exceeded-exception
- name: LifecycleMessage
  property_count: 0
  slug: amazon-codedeploy-lifecycle-message
- name: ListApplicationRevisionsInput
  property_count: 7
  slug: amazon-codedeploy-list-application-revisions-input
- name: ListApplicationRevisionsOutput
  property_count: 2
  slug: amazon-codedeploy-list-application-revisions-output
- name: ListApplicationsInput
  property_count: 1
  slug: amazon-codedeploy-list-applications-input
- name: ListApplicationsOutput
  property_count: 2
  slug: amazon-codedeploy-list-applications-output
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-codedeploy-list-applications-response
- name: ListDeploymentConfigsInput
  property_count: 1
  slug: amazon-codedeploy-list-deployment-configs-input
- name: ListDeploymentConfigsOutput
  property_count: 2
  slug: amazon-codedeploy-list-deployment-configs-output
- name: ListDeploymentGroupsInput
  property_count: 2
  slug: amazon-codedeploy-list-deployment-groups-input
- name: ListDeploymentGroupsOutput
  property_count: 3
  slug: amazon-codedeploy-list-deployment-groups-output
- name: ListDeploymentInstancesInput
  property_count: 4
  slug: amazon-codedeploy-list-deployment-instances-input
- name: ListDeploymentInstancesOutput
  property_count: 2
  slug: amazon-codedeploy-list-deployment-instances-output
- name: ListDeploymentTargetsInput
  property_count: 3
  slug: amazon-codedeploy-list-deployment-targets-input
- name: ListDeploymentTargetsOutput
  property_count: 2
  slug: amazon-codedeploy-list-deployment-targets-output
- name: ListDeploymentsInput
  property_count: 6
  slug: amazon-codedeploy-list-deployments-input
- name: ListDeploymentsOutput
  property_count: 2
  slug: amazon-codedeploy-list-deployments-output
- name: ListDeploymentsResponse
  property_count: 2
  slug: amazon-codedeploy-list-deployments-response
- name: ListGitHubAccountTokenNamesInput
  property_count: 1
  slug: amazon-codedeploy-list-git-hub-account-token-names-input
- name: ListGitHubAccountTokenNamesOutput
  property_count: 2
  slug: amazon-codedeploy-list-git-hub-account-token-names-output
- name: ListOnPremisesInstancesInput
  property_count: 3
  slug: amazon-codedeploy-list-on-premises-instances-input
- name: ListOnPremisesInstancesOutput
  property_count: 2
  slug: amazon-codedeploy-list-on-premises-instances-output
- name: ListStateFilterAction
  property_count: 0
  slug: amazon-codedeploy-list-state-filter-action
- name: ListTagsForResourceInput
  property_count: 2
  slug: amazon-codedeploy-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 2
  slug: amazon-codedeploy-list-tags-for-resource-output
- name: ListenerArnList
  property_count: 0
  slug: amazon-codedeploy-listener-arn-list
- name: ListenerArn
  property_count: 0
  slug: amazon-codedeploy-listener-arn
- name: LoadBalancerInfo
  property_count: 3
  slug: amazon-codedeploy-load-balancer-info
- name: LogTail
  property_count: 0
  slug: amazon-codedeploy-log-tail
- name: Message
  property_count: 0
  slug: amazon-codedeploy-message
- name: MinimumHealthyHosts
  property_count: 2
  slug: amazon-codedeploy-minimum-healthy-hosts
- name: MinimumHealthyHostsType
  property_count: 0
  slug: amazon-codedeploy-minimum-healthy-hosts-type
- name: MinimumHealthyHostsValue
  property_count: 0
  slug: amazon-codedeploy-minimum-healthy-hosts-value
- name: MultipleIamArnsProvidedException
  property_count: 0
  slug: amazon-codedeploy-multiple-iam-arns-provided-exception
- name: NextToken
  property_count: 0
  slug: amazon-codedeploy-next-token
- name: NullableBoolean
  property_count: 0
  slug: amazon-codedeploy-nullable-boolean
- name: OnPremisesTagSetList
  property_count: 0
  slug: amazon-codedeploy-on-premises-tag-set-list
- name: OnPremisesTagSet
  property_count: 1
  slug: amazon-codedeploy-on-premises-tag-set
- name: OperationNotSupportedException
  property_count: 0
  slug: amazon-codedeploy-operation-not-supported-exception
- name: OutdatedInstancesStrategy
  property_count: 0
  slug: amazon-codedeploy-outdated-instances-strategy
- name: Percentage
  property_count: 0
  slug: amazon-codedeploy-percentage
- name: PutLifecycleEventHookExecutionStatusInput
  property_count: 3
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-input
- name: PutLifecycleEventHookExecutionStatusOutput
  property_count: 1
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-output
- name: RawStringContent
  property_count: 0
  slug: amazon-codedeploy-raw-string-content
- name: RawString
  property_count: 2
  slug: amazon-codedeploy-raw-string
- name: RawStringSha256
  property_count: 0
  slug: amazon-codedeploy-raw-string-sha256
- name: RegisterApplicationRevisionInput
  property_count: 3
  slug: amazon-codedeploy-register-application-revision-input
- name: RegisterOnPremisesInstanceInput
  property_count: 3
  slug: amazon-codedeploy-register-on-premises-instance-input
- name: RegistrationStatus
  property_count: 0
  slug: amazon-codedeploy-registration-status
- name: RelatedDeployments
  property_count: 2
  slug: amazon-codedeploy-related-deployments
- name: RemoveTagsFromOnPremisesInstancesInput
  property_count: 2
  slug: amazon-codedeploy-remove-tags-from-on-premises-instances-input
- name: Repository
  property_count: 0
  slug: amazon-codedeploy-repository
- name: ResourceArnRequiredException
  property_count: 0
  slug: amazon-codedeploy-resource-arn-required-exception
- name: ResourceValidationException
  property_count: 0
  slug: amazon-codedeploy-resource-validation-exception
- name: RevisionDoesNotExistException
  property_count: 0
  slug: amazon-codedeploy-revision-does-not-exist-exception
- name: RevisionInfoList
  property_count: 0
  slug: amazon-codedeploy-revision-info-list
- name: RevisionInfo
  property_count: 2
  slug: amazon-codedeploy-revision-info
- name: RevisionLocationList
  property_count: 0
  slug: amazon-codedeploy-revision-location-list
- name: RevisionLocation
  property_count: 5
  slug: amazon-codedeploy-revision-location
- name: RevisionLocationType
  property_count: 0
  slug: amazon-codedeploy-revision-location-type
- name: RevisionRequiredException
  property_count: 0
  slug: amazon-codedeploy-revision-required-exception
- name: RoleRequiredException
  property_count: 0
  slug: amazon-codedeploy-role-required-exception
- name: Role
  property_count: 0
  slug: amazon-codedeploy-role
- name: RollbackInfo
  property_count: 3
  slug: amazon-codedeploy-rollback-info
- name: S3Bucket
  property_count: 0
  slug: amazon-codedeploy-s3-bucket
- name: S3Key
  property_count: 0
  slug: amazon-codedeploy-s3-key
- name: S3Location
  property_count: 5
  slug: amazon-codedeploy-s3-location
- name: ScriptName
  property_count: 0
  slug: amazon-codedeploy-script-name
- name: SkipWaitTimeForInstanceTerminationInput
  property_count: 1
  slug: amazon-codedeploy-skip-wait-time-for-instance-termination-input
- name: SortOrder
  property_count: 0
  slug: amazon-codedeploy-sort-order
- name: StopDeploymentInput
  property_count: 2
  slug: amazon-codedeploy-stop-deployment-input
- name: StopDeploymentOutput
  property_count: 2
  slug: amazon-codedeploy-stop-deployment-output
- name: StopStatus
  property_count: 0
  slug: amazon-codedeploy-stop-status
- name: TagFilterList
  property_count: 0
  slug: amazon-codedeploy-tag-filter-list
- name: TagFilter
  property_count: 3
  slug: amazon-codedeploy-tag-filter
- name: TagFilterType
  property_count: 0
  slug: amazon-codedeploy-tag-filter-type
- name: TagKeyList
  property_count: 0
  slug: amazon-codedeploy-tag-key-list
- name: TagLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-tag-limit-exceeded-exception
- name: TagList
  property_count: 0
  slug: amazon-codedeploy-tag-list
- name: TagRequiredException
  property_count: 0
  slug: amazon-codedeploy-tag-required-exception
- name: TagResourceInput
  property_count: 2
  slug: amazon-codedeploy-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-codedeploy-tag-resource-output
- name: Tag
  property_count: 2
  slug: amazon-codedeploy-tag
- name: TagSetListLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-tag-set-list-limit-exceeded-exception
- name: TargetArn
  property_count: 0
  slug: amazon-codedeploy-target-arn
- name: TargetFilterName
  property_count: 0
  slug: amazon-codedeploy-target-filter-name
- name: TargetFilters
  property_count: 0
  slug: amazon-codedeploy-target-filters
- name: TargetGroupInfoList
  property_count: 0
  slug: amazon-codedeploy-target-group-info-list
- name: TargetGroupInfo
  property_count: 1
  slug: amazon-codedeploy-target-group-info
- name: TargetGroupName
  property_count: 0
  slug: amazon-codedeploy-target-group-name
- name: TargetGroupPairInfoList
  property_count: 0
  slug: amazon-codedeploy-target-group-pair-info-list
- name: TargetGroupPairInfo
  property_count: 3
  slug: amazon-codedeploy-target-group-pair-info
- name: TargetIdList
  property_count: 0
  slug: amazon-codedeploy-target-id-list
- name: TargetId
  property_count: 0
  slug: amazon-codedeploy-target-id
- name: TargetInstances
  property_count: 3
  slug: amazon-codedeploy-target-instances
- name: TargetLabel
  property_count: 0
  slug: amazon-codedeploy-target-label
- name: TargetStatus
  property_count: 0
  slug: amazon-codedeploy-target-status
- name: TimeBasedCanary
  property_count: 2
  slug: amazon-codedeploy-time-based-canary
- name: TimeBasedLinear
  property_count: 2
  slug: amazon-codedeploy-time-based-linear
- name: TimeRange
  property_count: 2
  slug: amazon-codedeploy-time-range
- name: Time
  property_count: 0
  slug: amazon-codedeploy-time
- name: Timestamp
  property_count: 0
  slug: amazon-codedeploy-timestamp
- name: TrafficRoute
  property_count: 1
  slug: amazon-codedeploy-traffic-route
- name: TrafficRoutingConfig
  property_count: 3
  slug: amazon-codedeploy-traffic-routing-config
- name: TrafficRoutingType
  property_count: 0
  slug: amazon-codedeploy-traffic-routing-type
- name: TrafficWeight
  property_count: 0
  slug: amazon-codedeploy-traffic-weight
- name: TriggerConfigList
  property_count: 0
  slug: amazon-codedeploy-trigger-config-list
- name: TriggerConfig
  property_count: 3
  slug: amazon-codedeploy-trigger-config
- name: TriggerEventTypeList
  property_count: 0
  slug: amazon-codedeploy-trigger-event-type-list
- name: TriggerEventType
  property_count: 0
  slug: amazon-codedeploy-trigger-event-type
- name: TriggerName
  property_count: 0
  slug: amazon-codedeploy-trigger-name
- name: TriggerTargetArn
  property_count: 0
  slug: amazon-codedeploy-trigger-target-arn
- name: TriggerTargetsLimitExceededException
  property_count: 0
  slug: amazon-codedeploy-trigger-targets-limit-exceeded-exception
- name: UnsupportedActionForDeploymentTypeException
  property_count: 0
  slug: amazon-codedeploy-unsupported-action-for-deployment-type-exception
- name: UntagResourceInput
  property_count: 2
  slug: amazon-codedeploy-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-codedeploy-untag-resource-output
- name: UpdateApplicationInput
  property_count: 2
  slug: amazon-codedeploy-update-application-input
- name: UpdateDeploymentGroupInput
  property_count: 18
  slug: amazon-codedeploy-update-deployment-group-input
- name: UpdateDeploymentGroupOutput
  property_count: 1
  slug: amazon-codedeploy-update-deployment-group-output
- name: Value
  property_count: 0
  slug: amazon-codedeploy-value
- name: VersionId
  property_count: 0
  slug: amazon-codedeploy-version-id
- name: Version
  property_count: 0
  slug: amazon-codedeploy-version
- name: WaitTimeInMins
  property_count: 0
  slug: amazon-codedeploy-wait-time-in-mins
json_structures:
- name: Amazon CodeDeploy Add Tags To On Premises Instances Input Structure
  property_count: 2
  slug: amazon-codedeploy-add-tags-to-on-premises-instances-input-structure
- name: Amazon CodeDeploy Additional Deployment Status Info Structure
  property_count: 0
  slug: amazon-codedeploy-additional-deployment-status-info-structure
- name: Amazon CodeDeploy Alarm Configuration Structure
  property_count: 3
  slug: amazon-codedeploy-alarm-configuration-structure
- name: Amazon CodeDeploy Alarm List Structure
  property_count: 0
  slug: amazon-codedeploy-alarm-list-structure
- name: Amazon CodeDeploy Alarm Name Structure
  property_count: 0
  slug: amazon-codedeploy-alarm-name-structure
- name: Amazon CodeDeploy Alarm Structure
  property_count: 1
  slug: amazon-codedeploy-alarm-structure
- name: Amazon CodeDeploy Alarms Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-alarms-limit-exceeded-exception-structure
- name: Amazon CodeDeploy App Spec Content Structure
  property_count: 2
  slug: amazon-codedeploy-app-spec-content-structure
- name: Amazon CodeDeploy Application Already Exists Exception Structure
  property_count: 1
  slug: amazon-codedeploy-application-already-exists-exception-structure
- name: Amazon CodeDeploy Application Does Not Exist Exception Structure
  property_count: 1
  slug: amazon-codedeploy-application-does-not-exist-exception-structure
- name: Amazon CodeDeploy Application Id Structure
  property_count: 0
  slug: amazon-codedeploy-application-id-structure
- name: Amazon CodeDeploy Application Info Structure
  property_count: 6
  slug: amazon-codedeploy-application-info-structure
- name: Amazon CodeDeploy Application Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-application-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Application Name Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-application-name-required-exception-structure
- name: Amazon CodeDeploy Application Name Structure
  property_count: 0
  slug: amazon-codedeploy-application-name-structure
- name: Amazon CodeDeploy Application Revision Sort By Structure
  property_count: 0
  slug: amazon-codedeploy-application-revision-sort-by-structure
- name: Amazon CodeDeploy Applications Info List Structure
  property_count: 0
  slug: amazon-codedeploy-applications-info-list-structure
- name: Amazon CodeDeploy Applications List Structure
  property_count: 0
  slug: amazon-codedeploy-applications-list-structure
- name: Amazon CodeDeploy Arn Not Supported Exception Structure
  property_count: 0
  slug: amazon-codedeploy-arn-not-supported-exception-structure
- name: Amazon CodeDeploy Arn Structure
  property_count: 0
  slug: amazon-codedeploy-arn-structure
- name: Amazon CodeDeploy Auto Rollback Configuration Structure
  property_count: 2
  slug: amazon-codedeploy-auto-rollback-configuration-structure
- name: Amazon CodeDeploy Auto Rollback Event Structure
  property_count: 0
  slug: amazon-codedeploy-auto-rollback-event-structure
- name: Amazon CodeDeploy Auto Rollback Events List Structure
  property_count: 0
  slug: amazon-codedeploy-auto-rollback-events-list-structure
- name: Amazon CodeDeploy Auto Scaling Group Hook Structure
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-hook-structure
- name: Amazon CodeDeploy Auto Scaling Group List Structure
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-list-structure
- name: Amazon CodeDeploy Auto Scaling Group Name List Structure
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-name-list-structure
- name: Amazon CodeDeploy Auto Scaling Group Name Structure
  property_count: 0
  slug: amazon-codedeploy-auto-scaling-group-name-structure
- name: Amazon CodeDeploy Auto Scaling Group Structure
  property_count: 2
  slug: amazon-codedeploy-auto-scaling-group-structure
- name: Amazon CodeDeploy Batch Get Application Revisions Input Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-application-revisions-input-structure
- name: Amazon CodeDeploy Batch Get Application Revisions Output Structure
  property_count: 3
  slug: amazon-codedeploy-batch-get-application-revisions-output-structure
- name: Amazon CodeDeploy Batch Get Applications Input Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-applications-input-structure
- name: Amazon CodeDeploy Batch Get Applications Output Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-applications-output-structure
- name: Amazon CodeDeploy Batch Get Deployment Groups Input Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-groups-input-structure
- name: Amazon CodeDeploy Batch Get Deployment Groups Output Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-groups-output-structure
- name: Amazon CodeDeploy Batch Get Deployment Instances Input Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-instances-input-structure
- name: Amazon CodeDeploy Batch Get Deployment Instances Output Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-instances-output-structure
- name: Amazon CodeDeploy Batch Get Deployment Targets Input Structure
  property_count: 2
  slug: amazon-codedeploy-batch-get-deployment-targets-input-structure
- name: Amazon CodeDeploy Batch Get Deployment Targets Output Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployment-targets-output-structure
- name: Amazon CodeDeploy Batch Get Deployments Input Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployments-input-structure
- name: Amazon CodeDeploy Batch Get Deployments Output Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-deployments-output-structure
- name: Amazon CodeDeploy Batch Get On Premises Instances Input Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-on-premises-instances-input-structure
- name: Amazon CodeDeploy Batch Get On Premises Instances Output Structure
  property_count: 1
  slug: amazon-codedeploy-batch-get-on-premises-instances-output-structure
- name: Amazon CodeDeploy Batch Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-batch-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Blue Green Deployment Configuration Structure
  property_count: 3
  slug: amazon-codedeploy-blue-green-deployment-configuration-structure
- name: Amazon CodeDeploy Blue Instance Termination Option Structure
  property_count: 2
  slug: amazon-codedeploy-blue-instance-termination-option-structure
- name: Amazon CodeDeploy Boolean Structure
  property_count: 0
  slug: amazon-codedeploy-boolean-structure
- name: Amazon CodeDeploy Bucket Name Filter Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-bucket-name-filter-required-exception-structure
- name: Amazon CodeDeploy Bundle Type Structure
  property_count: 0
  slug: amazon-codedeploy-bundle-type-structure
- name: Amazon CodeDeploy Cloud Formation Resource Type Structure
  property_count: 0
  slug: amazon-codedeploy-cloud-formation-resource-type-structure
- name: Amazon CodeDeploy Cloud Formation Target Structure
  property_count: 7
  slug: amazon-codedeploy-cloud-formation-target-structure
- name: Amazon CodeDeploy Commit Id Structure
  property_count: 0
  slug: amazon-codedeploy-commit-id-structure
- name: Amazon CodeDeploy Compute Platform Structure
  property_count: 0
  slug: amazon-codedeploy-compute-platform-structure
- name: Amazon CodeDeploy Continue Deployment Input Structure
  property_count: 2
  slug: amazon-codedeploy-continue-deployment-input-structure
- name: Amazon CodeDeploy Create Application Input Structure
  property_count: 3
  slug: amazon-codedeploy-create-application-input-structure
- name: Amazon CodeDeploy Create Application Output Structure
  property_count: 1
  slug: amazon-codedeploy-create-application-output-structure
- name: Amazon CodeDeploy Create Application Request Structure
  property_count: 2
  slug: amazon-codedeploy-create-application-request-structure
- name: Amazon CodeDeploy Create Application Response Structure
  property_count: 1
  slug: amazon-codedeploy-create-application-response-structure
- name: Amazon CodeDeploy Create Deployment Config Input Structure
  property_count: 4
  slug: amazon-codedeploy-create-deployment-config-input-structure
- name: Amazon CodeDeploy Create Deployment Config Output Structure
  property_count: 1
  slug: amazon-codedeploy-create-deployment-config-output-structure
- name: Amazon CodeDeploy Create Deployment Group Input Structure
  property_count: 18
  slug: amazon-codedeploy-create-deployment-group-input-structure
- name: Amazon CodeDeploy Create Deployment Group Output Structure
  property_count: 1
  slug: amazon-codedeploy-create-deployment-group-output-structure
- name: Amazon CodeDeploy Create Deployment Input Structure
  property_count: 11
  slug: amazon-codedeploy-create-deployment-input-structure
- name: Amazon CodeDeploy Create Deployment Output Structure
  property_count: 1
  slug: amazon-codedeploy-create-deployment-output-structure
- name: Amazon CodeDeploy Create Deployment Request Structure
  property_count: 5
  slug: amazon-codedeploy-create-deployment-request-structure
- name: Amazon CodeDeploy Create Deployment Response Structure
  property_count: 1
  slug: amazon-codedeploy-create-deployment-response-structure
- name: Amazon CodeDeploy Delete Application Input Structure
  property_count: 1
  slug: amazon-codedeploy-delete-application-input-structure
- name: Amazon CodeDeploy Delete Deployment Config Input Structure
  property_count: 1
  slug: amazon-codedeploy-delete-deployment-config-input-structure
- name: Amazon CodeDeploy Delete Deployment Group Input Structure
  property_count: 2
  slug: amazon-codedeploy-delete-deployment-group-input-structure
- name: Amazon CodeDeploy Delete Deployment Group Output Structure
  property_count: 1
  slug: amazon-codedeploy-delete-deployment-group-output-structure
- name: Amazon CodeDeploy Delete Git Hub Account Token Input Structure
  property_count: 1
  slug: amazon-codedeploy-delete-git-hub-account-token-input-structure
- name: Amazon CodeDeploy Delete Git Hub Account Token Output Structure
  property_count: 1
  slug: amazon-codedeploy-delete-git-hub-account-token-output-structure
- name: Amazon CodeDeploy Delete Resources By External Id Input Structure
  property_count: 1
  slug: amazon-codedeploy-delete-resources-by-external-id-input-structure
- name: Amazon CodeDeploy Delete Resources By External Id Output Structure
  property_count: 0
  slug: amazon-codedeploy-delete-resources-by-external-id-output-structure
- name: Amazon CodeDeploy Deployment Already Completed Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-already-completed-exception-structure
- name: Amazon CodeDeploy Deployment Config Already Exists Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-already-exists-exception-structure
- name: Amazon CodeDeploy Deployment Config Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-does-not-exist-exception-structure
- name: Amazon CodeDeploy Deployment Config Id Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-id-structure
- name: Amazon CodeDeploy Deployment Config In Use Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-in-use-exception-structure
- name: Amazon CodeDeploy Deployment Config Info Structure
  property_count: 6
  slug: amazon-codedeploy-deployment-config-info-structure
- name: Amazon CodeDeploy Deployment Config Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Deployment Config Name Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-name-required-exception-structure
- name: Amazon CodeDeploy Deployment Config Name Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-config-name-structure
- name: Amazon CodeDeploy Deployment Configs List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-configs-list-structure
- name: Amazon CodeDeploy Deployment Creator Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-creator-structure
- name: Amazon CodeDeploy Deployment Does Not Exist Exception Structure
  property_count: 1
  slug: amazon-codedeploy-deployment-does-not-exist-exception-structure
- name: Amazon CodeDeploy Deployment Group Already Exists Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-already-exists-exception-structure
- name: Amazon CodeDeploy Deployment Group Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-does-not-exist-exception-structure
- name: Amazon CodeDeploy Deployment Group Id Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-id-structure
- name: Amazon CodeDeploy Deployment Group Info List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-info-list-structure
- name: Amazon CodeDeploy Deployment Group Info Structure
  property_count: 22
  slug: amazon-codedeploy-deployment-group-info-structure
- name: Amazon CodeDeploy Deployment Group Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Deployment Group Name Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-name-required-exception-structure
- name: Amazon CodeDeploy Deployment Group Name Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-group-name-structure
- name: Amazon CodeDeploy Deployment Groups List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-groups-list-structure
- name: Amazon CodeDeploy Deployment Id Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-id-required-exception-structure
- name: Amazon CodeDeploy Deployment Id Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-id-structure
- name: Amazon CodeDeploy Deployment Info Structure
  property_count: 30
  slug: amazon-codedeploy-deployment-info-structure
- name: Amazon CodeDeploy Deployment Is Not In Ready State Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-is-not-in-ready-state-exception-structure
- name: Amazon CodeDeploy Deployment Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Deployment Not Started Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-not-started-exception-structure
- name: Amazon CodeDeploy Deployment Option Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-option-structure
- name: Amazon CodeDeploy Deployment Overview Structure
  property_count: 6
  slug: amazon-codedeploy-deployment-overview-structure
- name: Amazon CodeDeploy Deployment Ready Action Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-ready-action-structure
- name: Amazon CodeDeploy Deployment Ready Option Structure
  property_count: 2
  slug: amazon-codedeploy-deployment-ready-option-structure
- name: Amazon CodeDeploy Deployment Status List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-status-list-structure
- name: Amazon CodeDeploy Deployment Status Message List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-status-message-list-structure
- name: Amazon CodeDeploy Deployment Status Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-status-structure
- name: Amazon CodeDeploy Deployment Style Structure
  property_count: 2
  slug: amazon-codedeploy-deployment-style-structure
- name: Amazon CodeDeploy Deployment Target Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-target-does-not-exist-exception-structure
- name: Amazon CodeDeploy Deployment Target Id Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-target-id-required-exception-structure
- name: Amazon CodeDeploy Deployment Target List Size Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-target-list-size-exceeded-exception-structure
- name: Amazon CodeDeploy Deployment Target List Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-target-list-structure
- name: Amazon CodeDeploy Deployment Target Structure
  property_count: 5
  slug: amazon-codedeploy-deployment-target-structure
- name: Amazon CodeDeploy Deployment Target Type Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-target-type-structure
- name: Amazon CodeDeploy Deployment Type Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-type-structure
- name: Amazon CodeDeploy Deployment Wait Type Structure
  property_count: 0
  slug: amazon-codedeploy-deployment-wait-type-structure
- name: Amazon CodeDeploy Deployments Info List Structure
  property_count: 0
  slug: amazon-codedeploy-deployments-info-list-structure
- name: Amazon CodeDeploy Deployments List Structure
  property_count: 0
  slug: amazon-codedeploy-deployments-list-structure
- name: Amazon CodeDeploy Deregister On Premises Instance Input Structure
  property_count: 1
  slug: amazon-codedeploy-deregister-on-premises-instance-input-structure
- name: Amazon CodeDeploy Description Structure
  property_count: 0
  slug: amazon-codedeploy-description-structure
- name: Amazon CodeDeploy Description Too Long Exception Structure
  property_count: 0
  slug: amazon-codedeploy-description-too-long-exception-structure
- name: Amazon CodeDeploy Diagnostics Structure
  property_count: 4
  slug: amazon-codedeploy-diagnostics-structure
- name: Amazon CodeDeploy Duration Structure
  property_count: 0
  slug: amazon-codedeploy-duration-structure
- name: Amazon CodeDeploy E Tag Structure
  property_count: 0
  slug: amazon-codedeploy-e-tag-structure
- name: Amazon CodeDeploy Ec2 Tag Filter List Structure
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-filter-list-structure
- name: Amazon CodeDeploy Ec2 Tag Filter Structure
  property_count: 3
  slug: amazon-codedeploy-ec2-tag-filter-structure
- name: Amazon CodeDeploy Ec2 Tag Filter Type Structure
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-filter-type-structure
- name: Amazon CodeDeploy Ec2 Tag Set List Structure
  property_count: 0
  slug: amazon-codedeploy-ec2-tag-set-list-structure
- name: Amazon CodeDeploy Ec2 Tag Set Structure
  property_count: 1
  slug: amazon-codedeploy-ec2-tag-set-structure
- name: Amazon CodeDeploy Ecs Cluster Name Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-cluster-name-structure
- name: Amazon CodeDeploy Ecs Service List Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-service-list-structure
- name: Amazon CodeDeploy Ecs Service Mapping Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-service-mapping-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Ecs Service Name Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-service-name-structure
- name: Amazon CodeDeploy Ecs Service Structure
  property_count: 2
  slug: amazon-codedeploy-ecs-service-structure
- name: Amazon CodeDeploy Ecs Target Structure
  property_count: 7
  slug: amazon-codedeploy-ecs-target-structure
- name: Amazon CodeDeploy Ecs Task Set Count Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-count-structure
- name: Amazon CodeDeploy Ecs Task Set Identifier Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-identifier-structure
- name: Amazon CodeDeploy Ecs Task Set List Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-list-structure
- name: Amazon CodeDeploy Ecs Task Set Status Structure
  property_count: 0
  slug: amazon-codedeploy-ecs-task-set-status-structure
- name: Amazon CodeDeploy Ecs Task Set Structure
  property_count: 8
  slug: amazon-codedeploy-ecs-task-set-structure
- name: Amazon CodeDeploy Elb Info List Structure
  property_count: 0
  slug: amazon-codedeploy-elb-info-list-structure
- name: Amazon CodeDeploy Elb Info Structure
  property_count: 1
  slug: amazon-codedeploy-elb-info-structure
- name: Amazon CodeDeploy Elb Name Structure
  property_count: 0
  slug: amazon-codedeploy-elb-name-structure
- name: Amazon CodeDeploy Error Code Structure
  property_count: 0
  slug: amazon-codedeploy-error-code-structure
- name: Amazon CodeDeploy Error Information Structure
  property_count: 2
  slug: amazon-codedeploy-error-information-structure
- name: Amazon CodeDeploy Error Message Structure
  property_count: 0
  slug: amazon-codedeploy-error-message-structure
- name: Amazon CodeDeploy External Id Structure
  property_count: 0
  slug: amazon-codedeploy-external-id-structure
- name: Amazon CodeDeploy File Exists Behavior Structure
  property_count: 0
  slug: amazon-codedeploy-file-exists-behavior-structure
- name: Amazon CodeDeploy Filter Value List Structure
  property_count: 0
  slug: amazon-codedeploy-filter-value-list-structure
- name: Amazon CodeDeploy Filter Value Structure
  property_count: 0
  slug: amazon-codedeploy-filter-value-structure
- name: Amazon CodeDeploy Generic Revision Info Structure
  property_count: 5
  slug: amazon-codedeploy-generic-revision-info-structure
- name: Amazon CodeDeploy Get Application Input Structure
  property_count: 1
  slug: amazon-codedeploy-get-application-input-structure
- name: Amazon CodeDeploy Get Application Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-application-output-structure
- name: Amazon CodeDeploy Get Application Response Structure
  property_count: 1
  slug: amazon-codedeploy-get-application-response-structure
- name: Amazon CodeDeploy Get Application Revision Input Structure
  property_count: 2
  slug: amazon-codedeploy-get-application-revision-input-structure
- name: Amazon CodeDeploy Get Application Revision Output Structure
  property_count: 3
  slug: amazon-codedeploy-get-application-revision-output-structure
- name: Amazon CodeDeploy Get Deployment Config Input Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-config-input-structure
- name: Amazon CodeDeploy Get Deployment Config Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-config-output-structure
- name: Amazon CodeDeploy Get Deployment Group Input Structure
  property_count: 2
  slug: amazon-codedeploy-get-deployment-group-input-structure
- name: Amazon CodeDeploy Get Deployment Group Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-group-output-structure
- name: Amazon CodeDeploy Get Deployment Input Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-input-structure
- name: Amazon CodeDeploy Get Deployment Instance Input Structure
  property_count: 2
  slug: amazon-codedeploy-get-deployment-instance-input-structure
- name: Amazon CodeDeploy Get Deployment Instance Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-instance-output-structure
- name: Amazon CodeDeploy Get Deployment Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-output-structure
- name: Amazon CodeDeploy Get Deployment Response Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-response-structure
- name: Amazon CodeDeploy Get Deployment Target Input Structure
  property_count: 2
  slug: amazon-codedeploy-get-deployment-target-input-structure
- name: Amazon CodeDeploy Get Deployment Target Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-deployment-target-output-structure
- name: Amazon CodeDeploy Get On Premises Instance Input Structure
  property_count: 1
  slug: amazon-codedeploy-get-on-premises-instance-input-structure
- name: Amazon CodeDeploy Get On Premises Instance Output Structure
  property_count: 1
  slug: amazon-codedeploy-get-on-premises-instance-output-structure
- name: Amazon CodeDeploy Git Hub Account Token Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-does-not-exist-exception-structure
- name: Amazon CodeDeploy Git Hub Account Token Name List Structure
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name-list-structure
- name: Amazon CodeDeploy Git Hub Account Token Name Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name-required-exception-structure
- name: Amazon CodeDeploy Git Hub Account Token Name Structure
  property_count: 0
  slug: amazon-codedeploy-git-hub-account-token-name-structure
- name: Amazon CodeDeploy Git Hub Location Structure
  property_count: 2
  slug: amazon-codedeploy-git-hub-location-structure
- name: Amazon CodeDeploy Green Fleet Provisioning Action Structure
  property_count: 0
  slug: amazon-codedeploy-green-fleet-provisioning-action-structure
- name: Amazon CodeDeploy Green Fleet Provisioning Option Structure
  property_count: 1
  slug: amazon-codedeploy-green-fleet-provisioning-option-structure
- name: Amazon CodeDeploy Iam Arn Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-iam-arn-required-exception-structure
- name: Amazon CodeDeploy Iam Session Arn Already Registered Exception Structure
  property_count: 0
  slug: amazon-codedeploy-iam-session-arn-already-registered-exception-structure
- name: Amazon CodeDeploy Iam Session Arn Structure
  property_count: 0
  slug: amazon-codedeploy-iam-session-arn-structure
- name: Amazon CodeDeploy Iam User Arn Already Registered Exception Structure
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn-already-registered-exception-structure
- name: Amazon CodeDeploy Iam User Arn Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn-required-exception-structure
- name: Amazon CodeDeploy Iam User Arn Structure
  property_count: 0
  slug: amazon-codedeploy-iam-user-arn-structure
- name: Amazon CodeDeploy Instance Action Structure
  property_count: 0
  slug: amazon-codedeploy-instance-action-structure
- name: Amazon CodeDeploy Instance Arn Structure
  property_count: 0
  slug: amazon-codedeploy-instance-arn-structure
- name: Amazon CodeDeploy Instance Count Structure
  property_count: 0
  slug: amazon-codedeploy-instance-count-structure
- name: Amazon CodeDeploy Instance Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-does-not-exist-exception-structure
- name: Amazon CodeDeploy Instance Id Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-id-required-exception-structure
- name: Amazon CodeDeploy Instance Id Structure
  property_count: 0
  slug: amazon-codedeploy-instance-id-structure
- name: Amazon CodeDeploy Instance Info List Structure
  property_count: 0
  slug: amazon-codedeploy-instance-info-list-structure
- name: Amazon CodeDeploy Instance Info Structure
  property_count: 7
  slug: amazon-codedeploy-instance-info-structure
- name: Amazon CodeDeploy Instance Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Instance Name Already Registered Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-name-already-registered-exception-structure
- name: Amazon CodeDeploy Instance Name List Structure
  property_count: 0
  slug: amazon-codedeploy-instance-name-list-structure
- name: Amazon CodeDeploy Instance Name Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-name-required-exception-structure
- name: Amazon CodeDeploy Instance Name Structure
  property_count: 0
  slug: amazon-codedeploy-instance-name-structure
- name: Amazon CodeDeploy Instance Not Registered Exception Structure
  property_count: 0
  slug: amazon-codedeploy-instance-not-registered-exception-structure
- name: Amazon CodeDeploy Instance Status List Structure
  property_count: 0
  slug: amazon-codedeploy-instance-status-list-structure
- name: Amazon CodeDeploy Instance Status Structure
  property_count: 0
  slug: amazon-codedeploy-instance-status-structure
- name: Amazon CodeDeploy Instance Summary List Structure
  property_count: 0
  slug: amazon-codedeploy-instance-summary-list-structure
- name: Amazon CodeDeploy Instance Summary Structure
  property_count: 6
  slug: amazon-codedeploy-instance-summary-structure
- name: Amazon CodeDeploy Instance Target Structure
  property_count: 7
  slug: amazon-codedeploy-instance-target-structure
- name: Amazon CodeDeploy Instance Type List Structure
  property_count: 0
  slug: amazon-codedeploy-instance-type-list-structure
- name: Amazon CodeDeploy Instance Type Structure
  property_count: 0
  slug: amazon-codedeploy-instance-type-structure
- name: Amazon CodeDeploy Instances List Structure
  property_count: 0
  slug: amazon-codedeploy-instances-list-structure
- name: Amazon CodeDeploy Invalid Alarm Config Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-alarm-config-exception-structure
- name: Amazon CodeDeploy Invalid Application Name Exception Structure
  property_count: 1
  slug: amazon-codedeploy-invalid-application-name-exception-structure
- name: Amazon CodeDeploy Invalid Arn Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-arn-exception-structure
- name: Amazon CodeDeploy Invalid Auto Rollback Config Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-auto-rollback-config-exception-structure
- name: Amazon CodeDeploy Invalid Auto Scaling Group Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-auto-scaling-group-exception-structure
- name: Amazon CodeDeploy Invalid Blue Green Deployment Configuration Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-blue-green-deployment-configuration-exception-structure
- name: Amazon CodeDeploy Invalid Bucket Name Filter Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-bucket-name-filter-exception-structure
- name: Amazon CodeDeploy Invalid Compute Platform Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-compute-platform-exception-structure
- name: Amazon CodeDeploy Invalid Deployed State Filter Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployed-state-filter-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Config Name Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-config-name-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Group Name Exception Structure
  property_count: 1
  slug: amazon-codedeploy-invalid-deployment-group-name-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Id Exception Structure
  property_count: 1
  slug: amazon-codedeploy-invalid-deployment-id-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Instance Type Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-instance-type-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Status Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-status-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Style Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-style-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Target Id Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-target-id-exception-structure
- name: Amazon CodeDeploy Invalid Deployment Wait Type Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-deployment-wait-type-exception-structure
- name: Amazon CodeDeploy Invalid Ec2 Tag Combination Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-ec2-tag-combination-exception-structure
- name: Amazon CodeDeploy Invalid Ec2 Tag Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-ec2-tag-exception-structure
- name: Amazon CodeDeploy Invalid Ecs Service Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-ecs-service-exception-structure
- name: Amazon CodeDeploy Invalid External Id Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-external-id-exception-structure
- name: Amazon CodeDeploy Invalid File Exists Behavior Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-file-exists-behavior-exception-structure
- name: Amazon CodeDeploy Invalid Git Hub Account Token Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-git-hub-account-token-exception-structure
- name: Amazon CodeDeploy Invalid Git Hub Account Token Name Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-git-hub-account-token-name-exception-structure
- name: Amazon CodeDeploy Invalid Iam Session Arn Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-iam-session-arn-exception-structure
- name: Amazon CodeDeploy Invalid Iam User Arn Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-iam-user-arn-exception-structure
- name: Amazon CodeDeploy Invalid Ignore Application Stop Failures Value Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-ignore-application-stop-failures-value-exception-structure
- name: Amazon CodeDeploy Invalid Instance Name Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-name-exception-structure
- name: Amazon CodeDeploy Invalid Instance Status Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-status-exception-structure
- name: Amazon CodeDeploy Invalid Instance Type Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-instance-type-exception-structure
- name: Amazon CodeDeploy Invalid Key Prefix Filter Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-key-prefix-filter-exception-structure
- name: Amazon CodeDeploy Invalid Lifecycle Event Hook Execution Id Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-lifecycle-event-hook-execution-id-exception-structure
- name: Amazon CodeDeploy Invalid Lifecycle Event Hook Execution Status Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-lifecycle-event-hook-execution-status-exception-structure
- name: Amazon CodeDeploy Invalid Load Balancer Info Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-load-balancer-info-exception-structure
- name: Amazon CodeDeploy Invalid Minimum Healthy Host Value Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-minimum-healthy-host-value-exception-structure
- name: Amazon CodeDeploy Invalid Next Token Exception Structure
  property_count: 1
  slug: amazon-codedeploy-invalid-next-token-exception-structure
- name: Amazon CodeDeploy Invalid On Premises Tag Combination Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-on-premises-tag-combination-exception-structure
- name: Amazon CodeDeploy Invalid Operation Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-operation-exception-structure
- name: Amazon CodeDeploy Invalid Registration Status Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-registration-status-exception-structure
- name: Amazon CodeDeploy Invalid Revision Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-revision-exception-structure
- name: Amazon CodeDeploy Invalid Role Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-role-exception-structure
- name: Amazon CodeDeploy Invalid Sort By Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-sort-by-exception-structure
- name: Amazon CodeDeploy Invalid Sort Order Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-sort-order-exception-structure
- name: Amazon CodeDeploy Invalid Tag Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-tag-exception-structure
- name: Amazon CodeDeploy Invalid Tag Filter Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-tag-filter-exception-structure
- name: Amazon CodeDeploy Invalid Tags To Add Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-tags-to-add-exception-structure
- name: Amazon CodeDeploy Invalid Target Filter Name Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-target-filter-name-exception-structure
- name: Amazon CodeDeploy Invalid Target Group Pair Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-target-group-pair-exception-structure
- name: Amazon CodeDeploy Invalid Target Instances Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-target-instances-exception-structure
- name: Amazon CodeDeploy Invalid Time Range Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-time-range-exception-structure
- name: Amazon CodeDeploy Invalid Traffic Routing Configuration Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-traffic-routing-configuration-exception-structure
- name: Amazon CodeDeploy Invalid Trigger Config Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-trigger-config-exception-structure
- name: Amazon CodeDeploy Invalid Update Outdated Instances Only Value Exception Structure
  property_count: 0
  slug: amazon-codedeploy-invalid-update-outdated-instances-only-value-exception-structure
- name: Amazon CodeDeploy Key Structure
  property_count: 0
  slug: amazon-codedeploy-key-structure
- name: Amazon CodeDeploy Lambda Function Alias Structure
  property_count: 0
  slug: amazon-codedeploy-lambda-function-alias-structure
- name: Amazon CodeDeploy Lambda Function Info Structure
  property_count: 5
  slug: amazon-codedeploy-lambda-function-info-structure
- name: Amazon CodeDeploy Lambda Function Name Structure
  property_count: 0
  slug: amazon-codedeploy-lambda-function-name-structure
- name: Amazon CodeDeploy Lambda Target Structure
  property_count: 7
  slug: amazon-codedeploy-lambda-target-structure
- name: Amazon CodeDeploy Last Deployment Info Structure
  property_count: 4
  slug: amazon-codedeploy-last-deployment-info-structure
- name: Amazon CodeDeploy Lifecycle Error Code Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-error-code-structure
- name: Amazon CodeDeploy Lifecycle Event Already Completed Exception Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-already-completed-exception-structure
- name: Amazon CodeDeploy Lifecycle Event Hook Execution Id Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-hook-execution-id-structure
- name: Amazon CodeDeploy Lifecycle Event List Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-list-structure
- name: Amazon CodeDeploy Lifecycle Event Name Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-name-structure
- name: Amazon CodeDeploy Lifecycle Event Status Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-event-status-structure
- name: Amazon CodeDeploy Lifecycle Event Structure
  property_count: 5
  slug: amazon-codedeploy-lifecycle-event-structure
- name: Amazon CodeDeploy Lifecycle Hook Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-hook-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Lifecycle Message Structure
  property_count: 0
  slug: amazon-codedeploy-lifecycle-message-structure
- name: Amazon CodeDeploy List Application Revisions Input Structure
  property_count: 7
  slug: amazon-codedeploy-list-application-revisions-input-structure
- name: Amazon CodeDeploy List Application Revisions Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-application-revisions-output-structure
- name: Amazon CodeDeploy List Applications Input Structure
  property_count: 1
  slug: amazon-codedeploy-list-applications-input-structure
- name: Amazon CodeDeploy List Applications Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-applications-output-structure
- name: Amazon CodeDeploy List Applications Response Structure
  property_count: 2
  slug: amazon-codedeploy-list-applications-response-structure
- name: Amazon CodeDeploy List Deployment Configs Input Structure
  property_count: 1
  slug: amazon-codedeploy-list-deployment-configs-input-structure
- name: Amazon CodeDeploy List Deployment Configs Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployment-configs-output-structure
- name: Amazon CodeDeploy List Deployment Groups Input Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployment-groups-input-structure
- name: Amazon CodeDeploy List Deployment Groups Output Structure
  property_count: 3
  slug: amazon-codedeploy-list-deployment-groups-output-structure
- name: Amazon CodeDeploy List Deployment Instances Input Structure
  property_count: 4
  slug: amazon-codedeploy-list-deployment-instances-input-structure
- name: Amazon CodeDeploy List Deployment Instances Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployment-instances-output-structure
- name: Amazon CodeDeploy List Deployment Targets Input Structure
  property_count: 3
  slug: amazon-codedeploy-list-deployment-targets-input-structure
- name: Amazon CodeDeploy List Deployment Targets Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployment-targets-output-structure
- name: Amazon CodeDeploy List Deployments Input Structure
  property_count: 6
  slug: amazon-codedeploy-list-deployments-input-structure
- name: Amazon CodeDeploy List Deployments Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployments-output-structure
- name: Amazon CodeDeploy List Deployments Response Structure
  property_count: 2
  slug: amazon-codedeploy-list-deployments-response-structure
- name: Amazon CodeDeploy List Git Hub Account Token Names Input Structure
  property_count: 1
  slug: amazon-codedeploy-list-git-hub-account-token-names-input-structure
- name: Amazon CodeDeploy List Git Hub Account Token Names Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-git-hub-account-token-names-output-structure
- name: Amazon CodeDeploy List On Premises Instances Input Structure
  property_count: 3
  slug: amazon-codedeploy-list-on-premises-instances-input-structure
- name: Amazon CodeDeploy List On Premises Instances Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-on-premises-instances-output-structure
- name: Amazon CodeDeploy List State Filter Action Structure
  property_count: 0
  slug: amazon-codedeploy-list-state-filter-action-structure
- name: Amazon CodeDeploy List Tags For Resource Input Structure
  property_count: 2
  slug: amazon-codedeploy-list-tags-for-resource-input-structure
- name: Amazon CodeDeploy List Tags For Resource Output Structure
  property_count: 2
  slug: amazon-codedeploy-list-tags-for-resource-output-structure
- name: Amazon CodeDeploy Listener Arn List Structure
  property_count: 0
  slug: amazon-codedeploy-listener-arn-list-structure
- name: Amazon CodeDeploy Listener Arn Structure
  property_count: 0
  slug: amazon-codedeploy-listener-arn-structure
- name: Amazon CodeDeploy Load Balancer Info Structure
  property_count: 3
  slug: amazon-codedeploy-load-balancer-info-structure
- name: Amazon CodeDeploy Log Tail Structure
  property_count: 0
  slug: amazon-codedeploy-log-tail-structure
- name: Amazon CodeDeploy Message Structure
  property_count: 0
  slug: amazon-codedeploy-message-structure
- name: Amazon CodeDeploy Minimum Healthy Hosts Structure
  property_count: 2
  slug: amazon-codedeploy-minimum-healthy-hosts-structure
- name: Amazon CodeDeploy Minimum Healthy Hosts Type Structure
  property_count: 0
  slug: amazon-codedeploy-minimum-healthy-hosts-type-structure
- name: Amazon CodeDeploy Minimum Healthy Hosts Value Structure
  property_count: 0
  slug: amazon-codedeploy-minimum-healthy-hosts-value-structure
- name: Amazon CodeDeploy Multiple Iam Arns Provided Exception Structure
  property_count: 0
  slug: amazon-codedeploy-multiple-iam-arns-provided-exception-structure
- name: Amazon CodeDeploy Next Token Structure
  property_count: 0
  slug: amazon-codedeploy-next-token-structure
- name: Amazon CodeDeploy Nullable Boolean Structure
  property_count: 0
  slug: amazon-codedeploy-nullable-boolean-structure
- name: Amazon CodeDeploy On Premises Tag Set List Structure
  property_count: 0
  slug: amazon-codedeploy-on-premises-tag-set-list-structure
- name: Amazon CodeDeploy On Premises Tag Set Structure
  property_count: 1
  slug: amazon-codedeploy-on-premises-tag-set-structure
- name: Amazon CodeDeploy Operation Not Supported Exception Structure
  property_count: 0
  slug: amazon-codedeploy-operation-not-supported-exception-structure
- name: Amazon CodeDeploy Outdated Instances Strategy Structure
  property_count: 0
  slug: amazon-codedeploy-outdated-instances-strategy-structure
- name: Amazon CodeDeploy Percentage Structure
  property_count: 0
  slug: amazon-codedeploy-percentage-structure
- name: Amazon CodeDeploy Put Lifecycle Event Hook Execution Status Input Structure
  property_count: 3
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-input-structure
- name: Amazon CodeDeploy Put Lifecycle Event Hook Execution Status Output Structure
  property_count: 1
  slug: amazon-codedeploy-put-lifecycle-event-hook-execution-status-output-structure
- name: Amazon CodeDeploy Raw String Content Structure
  property_count: 0
  slug: amazon-codedeploy-raw-string-content-structure
- name: Amazon CodeDeploy Raw String Sha256 Structure
  property_count: 0
  slug: amazon-codedeploy-raw-string-sha256-structure
- name: Amazon CodeDeploy Raw String Structure
  property_count: 2
  slug: amazon-codedeploy-raw-string-structure
- name: Amazon CodeDeploy Register Application Revision Input Structure
  property_count: 3
  slug: amazon-codedeploy-register-application-revision-input-structure
- name: Amazon CodeDeploy Register On Premises Instance Input Structure
  property_count: 3
  slug: amazon-codedeploy-register-on-premises-instance-input-structure
- name: Amazon CodeDeploy Registration Status Structure
  property_count: 0
  slug: amazon-codedeploy-registration-status-structure
- name: Amazon CodeDeploy Related Deployments Structure
  property_count: 2
  slug: amazon-codedeploy-related-deployments-structure
- name: Amazon CodeDeploy Remove Tags From On Premises Instances Input Structure
  property_count: 2
  slug: amazon-codedeploy-remove-tags-from-on-premises-instances-input-structure
- name: Amazon CodeDeploy Repository Structure
  property_count: 0
  slug: amazon-codedeploy-repository-structure
- name: Amazon CodeDeploy Resource Arn Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-resource-arn-required-exception-structure
- name: Amazon CodeDeploy Resource Validation Exception Structure
  property_count: 0
  slug: amazon-codedeploy-resource-validation-exception-structure
- name: Amazon CodeDeploy Revision Does Not Exist Exception Structure
  property_count: 0
  slug: amazon-codedeploy-revision-does-not-exist-exception-structure
- name: Amazon CodeDeploy Revision Info List Structure
  property_count: 0
  slug: amazon-codedeploy-revision-info-list-structure
- name: Amazon CodeDeploy Revision Info Structure
  property_count: 2
  slug: amazon-codedeploy-revision-info-structure
- name: Amazon CodeDeploy Revision Location List Structure
  property_count: 0
  slug: amazon-codedeploy-revision-location-list-structure
- name: Amazon CodeDeploy Revision Location Structure
  property_count: 5
  slug: amazon-codedeploy-revision-location-structure
- name: Amazon CodeDeploy Revision Location Type Structure
  property_count: 0
  slug: amazon-codedeploy-revision-location-type-structure
- name: Amazon CodeDeploy Revision Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-revision-required-exception-structure
- name: Amazon CodeDeploy Role Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-role-required-exception-structure
- name: Amazon CodeDeploy Role Structure
  property_count: 0
  slug: amazon-codedeploy-role-structure
- name: Amazon CodeDeploy Rollback Info Structure
  property_count: 3
  slug: amazon-codedeploy-rollback-info-structure
- name: Amazon CodeDeploy S3 Bucket Structure
  property_count: 0
  slug: amazon-codedeploy-s3-bucket-structure
- name: Amazon CodeDeploy S3 Key Structure
  property_count: 0
  slug: amazon-codedeploy-s3-key-structure
- name: Amazon CodeDeploy S3 Location Structure
  property_count: 5
  slug: amazon-codedeploy-s3-location-structure
- name: Amazon CodeDeploy Script Name Structure
  property_count: 0
  slug: amazon-codedeploy-script-name-structure
- name: Amazon CodeDeploy Skip Wait Time For Instance Termination Input Structure
  property_count: 1
  slug: amazon-codedeploy-skip-wait-time-for-instance-termination-input-structure
- name: Amazon CodeDeploy Sort Order Structure
  property_count: 0
  slug: amazon-codedeploy-sort-order-structure
- name: Amazon CodeDeploy Stop Deployment Input Structure
  property_count: 2
  slug: amazon-codedeploy-stop-deployment-input-structure
- name: Amazon CodeDeploy Stop Deployment Output Structure
  property_count: 2
  slug: amazon-codedeploy-stop-deployment-output-structure
- name: Amazon CodeDeploy Stop Status Structure
  property_count: 0
  slug: amazon-codedeploy-stop-status-structure
- name: Amazon CodeDeploy Tag Filter List Structure
  property_count: 0
  slug: amazon-codedeploy-tag-filter-list-structure
- name: Amazon CodeDeploy Tag Filter Structure
  property_count: 3
  slug: amazon-codedeploy-tag-filter-structure
- name: Amazon CodeDeploy Tag Filter Type Structure
  property_count: 0
  slug: amazon-codedeploy-tag-filter-type-structure
- name: Amazon CodeDeploy Tag Key List Structure
  property_count: 0
  slug: amazon-codedeploy-tag-key-list-structure
- name: Amazon CodeDeploy Tag Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-tag-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Tag List Structure
  property_count: 0
  slug: amazon-codedeploy-tag-list-structure
- name: Amazon CodeDeploy Tag Required Exception Structure
  property_count: 0
  slug: amazon-codedeploy-tag-required-exception-structure
- name: Amazon CodeDeploy Tag Resource Input Structure
  property_count: 2
  slug: amazon-codedeploy-tag-resource-input-structure
- name: Amazon CodeDeploy Tag Resource Output Structure
  property_count: 0
  slug: amazon-codedeploy-tag-resource-output-structure
- name: Amazon CodeDeploy Tag Set List Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-tag-set-list-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Tag Structure
  property_count: 2
  slug: amazon-codedeploy-tag-structure
- name: Amazon CodeDeploy Target Arn Structure
  property_count: 0
  slug: amazon-codedeploy-target-arn-structure
- name: Amazon CodeDeploy Target Filter Name Structure
  property_count: 0
  slug: amazon-codedeploy-target-filter-name-structure
- name: Amazon CodeDeploy Target Filters Structure
  property_count: 0
  slug: amazon-codedeploy-target-filters-structure
- name: Amazon CodeDeploy Target Group Info List Structure
  property_count: 0
  slug: amazon-codedeploy-target-group-info-list-structure
- name: Amazon CodeDeploy Target Group Info Structure
  property_count: 1
  slug: amazon-codedeploy-target-group-info-structure
- name: Amazon CodeDeploy Target Group Name Structure
  property_count: 0
  slug: amazon-codedeploy-target-group-name-structure
- name: Amazon CodeDeploy Target Group Pair Info List Structure
  property_count: 0
  slug: amazon-codedeploy-target-group-pair-info-list-structure
- name: Amazon CodeDeploy Target Group Pair Info Structure
  property_count: 3
  slug: amazon-codedeploy-target-group-pair-info-structure
- name: Amazon CodeDeploy Target Id List Structure
  property_count: 0
  slug: amazon-codedeploy-target-id-list-structure
- name: Amazon CodeDeploy Target Id Structure
  property_count: 0
  slug: amazon-codedeploy-target-id-structure
- name: Amazon CodeDeploy Target Instances Structure
  property_count: 3
  slug: amazon-codedeploy-target-instances-structure
- name: Amazon CodeDeploy Target Label Structure
  property_count: 0
  slug: amazon-codedeploy-target-label-structure
- name: Amazon CodeDeploy Target Status Structure
  property_count: 0
  slug: amazon-codedeploy-target-status-structure
- name: Amazon CodeDeploy Time Based Canary Structure
  property_count: 2
  slug: amazon-codedeploy-time-based-canary-structure
- name: Amazon CodeDeploy Time Based Linear Structure
  property_count: 2
  slug: amazon-codedeploy-time-based-linear-structure
- name: Amazon CodeDeploy Time Range Structure
  property_count: 2
  slug: amazon-codedeploy-time-range-structure
- name: Amazon CodeDeploy Time Structure
  property_count: 0
  slug: amazon-codedeploy-time-structure
- name: Amazon CodeDeploy Timestamp Structure
  property_count: 0
  slug: amazon-codedeploy-timestamp-structure
- name: Amazon CodeDeploy Traffic Route Structure
  property_count: 1
  slug: amazon-codedeploy-traffic-route-structure
- name: Amazon CodeDeploy Traffic Routing Config Structure
  property_count: 3
  slug: amazon-codedeploy-traffic-routing-config-structure
- name: Amazon CodeDeploy Traffic Routing Type Structure
  property_count: 0
  slug: amazon-codedeploy-traffic-routing-type-structure
- name: Amazon CodeDeploy Traffic Weight Structure
  property_count: 0
  slug: amazon-codedeploy-traffic-weight-structure
- name: Amazon CodeDeploy Trigger Config List Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-config-list-structure
- name: Amazon CodeDeploy Trigger Config Structure
  property_count: 3
  slug: amazon-codedeploy-trigger-config-structure
- name: Amazon CodeDeploy Trigger Event Type List Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-event-type-list-structure
- name: Amazon CodeDeploy Trigger Event Type Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-event-type-structure
- name: Amazon CodeDeploy Trigger Name Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-name-structure
- name: Amazon CodeDeploy Trigger Target Arn Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-target-arn-structure
- name: Amazon CodeDeploy Trigger Targets Limit Exceeded Exception Structure
  property_count: 0
  slug: amazon-codedeploy-trigger-targets-limit-exceeded-exception-structure
- name: Amazon CodeDeploy Unsupported Action For Deployment Type Exception Structure
  property_count: 0
  slug: amazon-codedeploy-unsupported-action-for-deployment-type-exception-structure
- name: Amazon CodeDeploy Untag Resource Input Structure
  property_count: 2
  slug: amazon-codedeploy-untag-resource-input-structure
- name: Amazon CodeDeploy Untag Resource Output Structure
  property_count: 0
  slug: amazon-codedeploy-untag-resource-output-structure
- name: Amazon CodeDeploy Update Application Input Structure
  property_count: 2
  slug: amazon-codedeploy-update-application-input-structure
- name: Amazon CodeDeploy Update Deployment Group Input Structure
  property_count: 18
  slug: amazon-codedeploy-update-deployment-group-input-structure
- name: Amazon CodeDeploy Update Deployment Group Output Structure
  property_count: 1
  slug: amazon-codedeploy-update-deployment-group-output-structure
- name: Amazon CodeDeploy Value Structure
  property_count: 0
  slug: amazon-codedeploy-value-structure
- name: Amazon CodeDeploy Version Id Structure
  property_count: 0
  slug: amazon-codedeploy-version-id-structure
- name: Amazon CodeDeploy Version Structure
  property_count: 0
  slug: amazon-codedeploy-version-structure
- name: Amazon CodeDeploy Wait Time In Mins Structure
  property_count: 0
  slug: amazon-codedeploy-wait-time-in-mins-structure
jsonld:
- class_count: 16
  name: Amazon Codedeploy Context
  property_count: 29
  slug: amazon-codedeploy-context
layout: provider
modified: '2026-09-16'
name: Amazon CodeDeploy
nav: Providers
network: true
overview: 'Amazon CodeDeploy is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Applications API, Deployments API, and AWS CodeDeploy API. Tagged areas include Amazon, Amazon Web Services, Deployment, DevOps, and CI/CD.


  The Amazon CodeDeploy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Amazon CodeDeploy''s developer surface includes changelog, CLI, support, API reference, authentication, getting-started guide, pricing, and 52 more developer resources.'
plans:
- name: Amazon CodeDeploy Plans Pricing
  plan_count: 2
  slug: amazon-codedeploy-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 33
  name: Amazon CodeDeploy Rate Limits
  slug: amazon-codedeploy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CodeDeploy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-codedeploy-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon CodeDeploy API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: amazon-codedeploy-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amazon CodeDeploy API Rules
  rule_count: 16
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 9
  slug: amazon-codedeploy-spectral-rules
score:
  band: exemplar
  composite: 78.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 76.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.48
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.0
    catalog_earned_first_party: 20.0
    catalog_gap: 26.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 81.9
    developer_ergonomics: 80.2
    discoverability: 80.4
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 78.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codedeploy/amazon-codedeploy-2026-07-25T195954.png
security:
- kind: authentication
  name: Amazon CodeDeploy Authentication
  slug: amazon-codedeploy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeDeploy Domain Security
  slug: amazon-codedeploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeDeploy Vulnerability Disclosure
  slug: amazon-codedeploy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeDeploy Trust Center
  slug: amazon-codedeploy-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-codedeploy
tags:
- Amazon
- Amazon Web Services
- Deployment
- DevOps
- CI/CD
- Release Management
- Blue/Green Deployment
- Developer Tools
use_cases:
- description: Use blue/green deployments to update applications without downtime by routing traffic to a new environment while keeping the original environment available for rollback.
  name: Zero-Downtime Application Updates
- description: Deploy new Lambda function versions with canary or linear traffic shifting to gradually migrate traffic from the current version to the updated function version.
  name: Lambda Function Updates
- description: Deploy updated container tasks to ECS services with blue/green deployments and configurable traffic shifting through an Application Load Balancer.
  name: ECS Service Deployment
- description: Extend cloud-based deployment automation to on-premises servers using the CodeDeploy agent and on-premises instance registration.
  name: On-Premises Application Deployment
- description: Use CodeDeploy as the deployment stage in an AWS CodePipeline for fully automated continuous delivery from source code to production.
  name: Multi-Stage CD Pipeline
website: https://aws.amazon.com/codedeploy/
---
