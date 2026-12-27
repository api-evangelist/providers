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
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 2
  name: Argo Agentic Access
  operation_count: 48
  slug: argo-agentic-access
  summary_line: 48 operations · 29 acting · 2 human-in-the-loop
api_count: 5
apis:
- description: Kubernetes-native API for the Argo Events event-driven automation framework. Exposes CRD-based resources including EventSource, EventBus, and Sensor for triggering Argo Workflows and Kubernetes action
  name: Argo Events API
  slug: argo-events-api
- description: Kubernetes CRD-based API for Argo Rollouts progressive delivery controller. Provides Rollout and AnalysisTemplate resources for managing canary and blue-green deployment strategies with automated anal
  name: Argo Rollouts API
  slug: argo-rollouts-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for creating, querying, syncing, and deleting Argo CD GitOps applications.
  name: Argo Applications API
  slug: argo-applications-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for registering and managing target Kubernetes clusters for application deployment.
  name: Argo Clusters API
  slug: argo-clusters-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for managing scheduled cron workflows
  name: Argo Cron Workflows API
  slug: argo-cron-workflows-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Server information and version endpoints
  name: Argo Info API
  slug: argo-info-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for managing Argo CD projects that provide governance and access control for applications.
  name: Argo Projects API
  slug: argo-projects-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for registering and managing Git and Helm chart repositories used as application sources.
  name: Argo Repositories API
  slug: argo-repositories-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Authentication operations for obtaining and invalidating bearer tokens.
  name: Argo Session API
  slug: argo-session-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for reading Argo CD server configuration and settings.
  name: Argo Settings API
  slug: argo-settings-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Server version information endpoint.
  name: Argo Version API
  slug: argo-version-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for accessing archived workflow records
  name: Argo Workflow Archives API
  slug: argo-workflow-archives-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for managing reusable workflow templates
  name: Argo Workflow Templates API
  slug: argo-workflow-templates-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: Operations for managing workflow executions
  name: Argo Workflows API
  slug: argo-workflows-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The ArchivedWorkflowService API from Argo, for archivedworkflowservice.
  name: Argo Archived Workflow Service API
  slug: argo-archivedworkflowservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The ArtifactService API from Argo, for artifactservice.
  name: Argo Artifact Service API
  slug: argo-artifactservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The ClusterWorkflowTemplateService API from Argo, for clusterworkflowtemplateservice.
  name: Argo Cluster Workflow Template Service API
  slug: argo-clusterworkflowtemplateservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The CronWorkflowService API from Argo, for cronworkflowservice.
  name: Argo Cron Workflow Service API
  slug: argo-cronworkflowservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The EventSourceService API from Argo, for eventsourceservice.
  name: Argo Event Source Service API
  slug: argo-eventsourceservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The InfoService API from Argo, for infoservice.
  name: Argo Info Service API
  slug: argo-infoservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The SensorService API from Argo, for sensorservice.
  name: Argo Sensor Service API
  slug: argo-sensorservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The SyncService API from Argo, for syncservice.
  name: Argo Sync Service API
  slug: argo-syncservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The WorkflowService API from Argo, for workflowservice.
  name: Argo Workflow Service API
  slug: argo-workflowservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The WorkflowTemplateService API from Argo, for workflowtemplateservice.
  name: Argo Workflow Template Service API
  slug: argo-workflowtemplateservice-api
- baseURL: https://localhost:2746/api/v1
  baseurl_source: declared
  description: The Event Service API from Argo, for event service.
  name: Argo Event Service API
  slug: argo-event-service-api
artifact_total: 251
asyncapis:
- description: Argo Events is a Kubernetes-native event-driven automation framework that listens to over 20 event sources and triggers Argo Workflows, Kubernetes objects, HTTP requests, and other actions in response
  name: Argo Events
  slug: argo-events-asyncapi
collections:
- collection_type: open
  name: Argo CD Applications API
  slug: open-argo-applications-api
- collection_type: open
  name: Argo CD API
  slug: open-argo-cd
- collection_type: open
  name: Argo CD Applications Clusters API
  slug: open-argo-clusters-api
- collection_type: open
  name: Argo CD Applications Cron Workflows API
  slug: open-argo-cron-workflows-api
- collection_type: open
  name: Argo CD Applications Info API
  slug: open-argo-info-api
- collection_type: open
  name: Argo CD Applications Projects API
  slug: open-argo-projects-api
- collection_type: open
  name: Argo CD Applications Repositories API
  slug: open-argo-repositories-api
- collection_type: open
  name: Argo CD Applications Session API
  slug: open-argo-session-api
- collection_type: open
  name: Argo CD Applications Settings API
  slug: open-argo-settings-api
- collection_type: open
  name: Argo CD Applications Version API
  slug: open-argo-version-api
- collection_type: open
  name: Argo CD Applications Workflow Archives API
  slug: open-argo-workflow-archives-api
- collection_type: open
  name: Argo CD Applications Workflow Templates API
  slug: open-argo-workflow-templates-api
- collection_type: open
  name: Argo CD Applications Workflows API
  slug: open-argo-workflows-api
- collection_type: open
  name: Argo Workflows API
  slug: open-argo-workflows
common:
- group: design
  href: https://artifacts.apis.io/argo/rules/argo-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/argo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/argo/rules/argo-rules.yml
  title: ''
  type: Spectral
  url: rules/argo-rules.yml
- group: design
  href: https://artifacts.apis.io/argo/rules/argo-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/argo-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/argo/rules/argo-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/argo-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/argo/vocabulary/argo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/argo-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/argo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/argo/data-model/argo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/argo-data-model.yml
- group: design
  href: https://artifacts.apis.io/argo/errors/argo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/argo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/argo/conformance/argo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/argo-conformance.yml
- group: other
  href: https://artifacts.apis.io/argo/hosts/argo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/argo-hosts.yml
- group: build
  href: https://artifacts.apis.io/argo/integrations/argo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/argo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/argo/vendors/argo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/argo-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/argo/plans/argo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/argo/rate-limits/argo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/argo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/argo/finops/argo-finops.yml
  title: ''
  type: FinOps
  url: finops/argo-finops.yml
- group: other
  href: https://artifacts.apis.io/argo/capabilities/argo-capability-edges.yml
  title: Argo Business Capability Map
  type: X-CapabilityMap
  url: capabilities/argo-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/argoproj/argo-events/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/argoproj/argo-events/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/argoproj/argo-events/blob/master/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/argoproj/argo-events/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/argoproj/argo-events/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/argo/agentic-access/argo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/argo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/argo/security/argo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/argo/authentication/argo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/argo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/argo-ai
- group: company
  title: ''
  type: Website
  url: https://argoproj.github.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argoproj
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/argoproj/argoproj
- group: company
  title: ''
  type: Blog
  url: https://blog.argoproj.io/
- group: operate
  title: ''
  type: Support
  url: https://github.com/argoproj/argo-workflows/issues
- group: design
  href: https://artifacts.apis.io/argo/json-ld/argo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/argo-context.jsonld
- group: design
  href: https://artifacts.apis.io/argo/rules/argo-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/argo-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/argo/vocabulary/argo-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/argo-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/argo/terms/argo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/argo-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/argo/data-license/argo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/argo-data-license.yml
created: '2025-01-01'
description: Argo is a collection of open-source Kubernetes-native tools for workflows, events, CI/CD, and progressive delivery. The project includes Argo Workflows (container-native workflow engine), Argo CD (declarative GitOps continuous delivery), Argo Events (event-driven automation framework), and Argo Rollouts (progressive delivery with canary and blue-green strategies). Argo is a CNCF graduated project governed by the Linux Foundation.
examples:
- key_count: 4
  name: Argo Application Example
  slug: argo-application-example
- key_count: 2
  name: Argo Cd App Project Example
  slug: argo-cd-app-project-example
- key_count: 3
  name: Argo Cd Application Destination Example
  slug: argo-cd-application-destination-example
- key_count: 5
  name: Argo Cd Application Example
  slug: argo-cd-application-example
- key_count: 1
  name: Argo Cd Application List Example
  slug: argo-cd-application-list-example
- key_count: 6
  name: Argo Cd Application Source Example
  slug: argo-cd-application-source-example
- key_count: 5
  name: Argo Cd Application Spec Example
  slug: argo-cd-application-spec-example
- key_count: 3
  name: Argo Cd Application Status Example
  slug: argo-cd-application-status-example
- key_count: 4
  name: Argo Cd Cluster Example
  slug: argo-cd-cluster-example
- key_count: 1
  name: Argo Cd Cluster List Example
  slug: argo-cd-cluster-list-example
- key_count: 1
  name: Argo Cd Project List Example
  slug: argo-cd-project-list-example
- key_count: 4
  name: Argo Cd Repository Example
  slug: argo-cd-repository-example
- key_count: 1
  name: Argo Cd Repository List Example
  slug: argo-cd-repository-list-example
- key_count: 6
  name: Argo Cd Settings Example
  slug: argo-cd-settings-example
- key_count: 3
  name: Argo Cd Sync Policy Example
  slug: argo-cd-sync-policy-example
- key_count: 5
  name: Argo Cd Sync Request Example
  slug: argo-cd-sync-request-example
- key_count: 5
  name: Argo Cd Version Message Example
  slug: argo-cd-version-message-example
- key_count: 5
  name: Argo Rollout Example
  slug: argo-rollout-example
- key_count: 4
  name: Argo Workflow Example
  slug: argo-workflow-example
- key_count: 2
  name: Argo Workflows Arguments Example
  slug: argo-workflows-arguments-example
- key_count: 7
  name: Argo Workflows Artifact Example
  slug: argo-workflows-artifact-example
- key_count: 3
  name: Argo Workflows Cron Workflow Create Request Example
  slug: argo-workflows-cron-workflow-create-request-example
- key_count: 5
  name: Argo Workflows Cron Workflow Example
  slug: argo-workflows-cron-workflow-example
- key_count: 3
  name: Argo Workflows Cron Workflow List Example
  slug: argo-workflows-cron-workflow-list-example
- key_count: 9
  name: Argo Workflows Cron Workflow Spec Example
  slug: argo-workflows-cron-workflow-spec-example
- key_count: 3
  name: Argo Workflows Cron Workflow Status Example
  slug: argo-workflows-cron-workflow-status-example
- key_count: 3
  name: Argo Workflows Cron Workflow Update Request Example
  slug: argo-workflows-cron-workflow-update-request-example
- key_count: 8
  name: Argo Workflows Dag Task Example
  slug: argo-workflows-dag-task-example
- key_count: 2
  name: Argo Workflows Info Response Example
  slug: argo-workflows-info-response-example
- key_count: 2
  name: Argo Workflows Inputs Example
  slug: argo-workflows-inputs-example
- key_count: 2
  name: Argo Workflows Log Entry Example
  slug: argo-workflows-log-entry-example
- key_count: 12
  name: Argo Workflows Node Status Example
  slug: argo-workflows-node-status-example
- key_count: 9
  name: Argo Workflows Object Meta Example
  slug: argo-workflows-object-meta-example
- key_count: 4
  name: Argo Workflows Outputs Example
  slug: argo-workflows-outputs-example
- key_count: 6
  name: Argo Workflows Parameter Example
  slug: argo-workflows-parameter-example
- key_count: 3
  name: Argo Workflows Retry Strategy Example
  slug: argo-workflows-retry-strategy-example
- key_count: 13
  name: Argo Workflows Template Example
  slug: argo-workflows-template-example
- key_count: 8
  name: Argo Workflows Version Example
  slug: argo-workflows-version-example
- key_count: 4
  name: Argo Workflows Workflow Create Request Example
  slug: argo-workflows-workflow-create-request-example
- key_count: 5
  name: Argo Workflows Workflow Example
  slug: argo-workflows-workflow-example
- key_count: 3
  name: Argo Workflows Workflow List Example
  slug: argo-workflows-workflow-list-example
- key_count: 3
  name: Argo Workflows Workflow Resubmit Request Example
  slug: argo-workflows-workflow-resubmit-request-example
- key_count: 3
  name: Argo Workflows Workflow Resume Request Example
  slug: argo-workflows-workflow-resume-request-example
- key_count: 5
  name: Argo Workflows Workflow Retry Request Example
  slug: argo-workflows-workflow-retry-request-example
- key_count: 16
  name: Argo Workflows Workflow Spec Example
  slug: argo-workflows-workflow-spec-example
- key_count: 11
  name: Argo Workflows Workflow Status Example
  slug: argo-workflows-workflow-status-example
- key_count: 7
  name: Argo Workflows Workflow Step Example
  slug: argo-workflows-workflow-step-example
- key_count: 4
  name: Argo Workflows Workflow Stop Request Example
  slug: argo-workflows-workflow-stop-request-example
- key_count: 3
  name: Argo Workflows Workflow Template Create Request Example
  slug: argo-workflows-workflow-template-create-request-example
- key_count: 4
  name: Argo Workflows Workflow Template Example
  slug: argo-workflows-workflow-template-example
- key_count: 3
  name: Argo Workflows Workflow Template List Example
  slug: argo-workflows-workflow-template-list-example
- key_count: 3
  name: Argo Workflows Workflow Template Update Request Example
  slug: argo-workflows-workflow-template-update-request-example
features:
- description: Container-native workflow engine for orchestrating parallel jobs and ML pipelines on Kubernetes.
  name: Argo Workflows
- description: Declarative GitOps continuous delivery tool that syncs Kubernetes application state from Git.
  name: Argo CD
- description: Event-driven automation framework supporting 20+ event sources to trigger Kubernetes workflows.
  name: Argo Events
- description: Progressive delivery controller with canary, blue-green, and experiment strategies for Kubernetes.
  name: Argo Rollouts
- description: All four Argo projects are CNCF graduated, ensuring production-quality governance and stability.
  name: CNCF Graduated
- description: All tools are implemented as Kubernetes CRDs and controllers, integrating natively with the platform.
  name: Kubernetes-Native
finops:
- has_sources: false
  method: generated
  name: Argo Finops
  primary_unit: request
  service_category: API
  slug: argo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/argo.png
integrations:
- description: Argo CD natively renders Helm charts; Argo Workflows can execute Helm operations as steps.
  name: Helm
- description: Argo CD supports Kustomize overlays for environment-specific application configuration.
  name: Kustomize
- description: All Argo tools expose Prometheus metrics for monitoring workflow and deployment health.
  name: Prometheus
- description: Argo CD and Argo Workflows support Slack notifications for deployment and workflow events.
  name: Slack
- description: Deep integration with GitHub webhooks for triggering workflows and CD syncs.
  name: GitHub
- description: Argo Workflows uses S3 as an artifact repository for passing data between workflow steps.
  name: Amazon S3
json_schemas:
- name: AppProject
  property_count: 2
  slug: argo-app-project
- name: ApplicationList
  property_count: 1
  slug: argo-application-list
- name: Argo CD Application Spec
  property_count: 4
  slug: argo-application
- name: AppProject
  property_count: 2
  slug: argo-cd-app-project
- name: ApplicationDestination
  property_count: 3
  slug: argo-cd-application-destination
- name: ApplicationList
  property_count: 1
  slug: argo-cd-application-list
- name: Application
  property_count: 5
  slug: argo-cd-application
- name: ApplicationSource
  property_count: 6
  slug: argo-cd-application-source
- name: ApplicationSpec
  property_count: 5
  slug: argo-cd-application-spec
- name: ApplicationStatus
  property_count: 3
  slug: argo-cd-application-status
- name: ClusterList
  property_count: 1
  slug: argo-cd-cluster-list
- name: Cluster
  property_count: 4
  slug: argo-cd-cluster
- name: ProjectList
  property_count: 1
  slug: argo-cd-project-list
- name: RepositoryList
  property_count: 1
  slug: argo-cd-repository-list
- name: Repository
  property_count: 4
  slug: argo-cd-repository
- name: Settings
  property_count: 6
  slug: argo-cd-settings
- name: SyncPolicy
  property_count: 3
  slug: argo-cd-sync-policy
- name: SyncRequest
  property_count: 5
  slug: argo-cd-sync-request
- name: VersionMessage
  property_count: 5
  slug: argo-cd-version-message
- name: ClusterList
  property_count: 1
  slug: argo-cluster-list
- name: Cluster
  property_count: 4
  slug: argo-cluster
- name: CronWorkflowCreateRequest
  property_count: 3
  slug: argo-cron-workflow-create-request
- name: CronWorkflowList
  property_count: 3
  slug: argo-cron-workflow-list
- name: CronWorkflow
  property_count: 5
  slug: argo-cron-workflow
- name: CronWorkflowUpdateRequest
  property_count: 3
  slug: argo-cron-workflow-update-request
- name: InfoResponse
  property_count: 2
  slug: argo-info-response
- name: ProjectList
  property_count: 1
  slug: argo-project-list
- name: RepositoryList
  property_count: 1
  slug: argo-repository-list
- name: Repository
  property_count: 4
  slug: argo-repository
- name: Argo Rollout Spec
  property_count: 5
  slug: argo-rollout
- name: Settings
  property_count: 6
  slug: argo-settings
- name: SyncRequest
  property_count: 5
  slug: argo-sync-request
- name: VersionMessage
  property_count: 5
  slug: argo-version-message
- name: Version
  property_count: 8
  slug: argo-version
- name: WorkflowCreateRequest
  property_count: 4
  slug: argo-workflow-create-request
- name: WorkflowList
  property_count: 3
  slug: argo-workflow-list
- name: WorkflowResumeRequest
  property_count: 3
  slug: argo-workflow-resume-request
- name: WorkflowRetryRequest
  property_count: 5
  slug: argo-workflow-retry-request
- name: Argo Workflow Spec
  property_count: 4
  slug: argo-workflow
- name: WorkflowStopRequest
  property_count: 4
  slug: argo-workflow-stop-request
- name: WorkflowTemplateCreateRequest
  property_count: 3
  slug: argo-workflow-template-create-request
- name: WorkflowTemplateList
  property_count: 3
  slug: argo-workflow-template-list
- name: WorkflowTemplate
  property_count: 4
  slug: argo-workflow-template
- name: WorkflowTemplateUpdateRequest
  property_count: 3
  slug: argo-workflow-template-update-request
- name: Arguments
  property_count: 2
  slug: argo-workflows-arguments
- name: Artifact
  property_count: 7
  slug: argo-workflows-artifact
- name: CronWorkflowCreateRequest
  property_count: 3
  slug: argo-workflows-cron-workflow-create-request
- name: CronWorkflowList
  property_count: 3
  slug: argo-workflows-cron-workflow-list
- name: CronWorkflow
  property_count: 5
  slug: argo-workflows-cron-workflow
- name: CronWorkflowSpec
  property_count: 9
  slug: argo-workflows-cron-workflow-spec
- name: CronWorkflowStatus
  property_count: 3
  slug: argo-workflows-cron-workflow-status
- name: CronWorkflowUpdateRequest
  property_count: 3
  slug: argo-workflows-cron-workflow-update-request
- name: DAGTask
  property_count: 8
  slug: argo-workflows-dag-task
- name: InfoResponse
  property_count: 2
  slug: argo-workflows-info-response
- name: Inputs
  property_count: 2
  slug: argo-workflows-inputs
- name: LogEntry
  property_count: 2
  slug: argo-workflows-log-entry
- name: NodeStatus
  property_count: 12
  slug: argo-workflows-node-status
- name: ObjectMeta
  property_count: 9
  slug: argo-workflows-object-meta
- name: Outputs
  property_count: 4
  slug: argo-workflows-outputs
- name: Parameter
  property_count: 6
  slug: argo-workflows-parameter
- name: RetryStrategy
  property_count: 3
  slug: argo-workflows-retry-strategy
- name: Template
  property_count: 13
  slug: argo-workflows-template
- name: Version
  property_count: 8
  slug: argo-workflows-version
- name: WorkflowCreateRequest
  property_count: 4
  slug: argo-workflows-workflow-create-request
- name: WorkflowList
  property_count: 3
  slug: argo-workflows-workflow-list
- name: WorkflowResubmitRequest
  property_count: 3
  slug: argo-workflows-workflow-resubmit-request
- name: WorkflowResumeRequest
  property_count: 3
  slug: argo-workflows-workflow-resume-request
- name: WorkflowRetryRequest
  property_count: 5
  slug: argo-workflows-workflow-retry-request
- name: Workflow
  property_count: 5
  slug: argo-workflows-workflow
- name: WorkflowSpec
  property_count: 16
  slug: argo-workflows-workflow-spec
- name: WorkflowStatus
  property_count: 11
  slug: argo-workflows-workflow-status
- name: WorkflowStep
  property_count: 7
  slug: argo-workflows-workflow-step
- name: WorkflowStopRequest
  property_count: 4
  slug: argo-workflows-workflow-stop-request
- name: WorkflowTemplateCreateRequest
  property_count: 3
  slug: argo-workflows-workflow-template-create-request
- name: WorkflowTemplateList
  property_count: 3
  slug: argo-workflows-workflow-template-list
- name: WorkflowTemplate
  property_count: 4
  slug: argo-workflows-workflow-template
- name: WorkflowTemplateUpdateRequest
  property_count: 3
  slug: argo-workflows-workflow-template-update-request
json_structures:
- name: Argo Application Structure
  property_count: 4
  slug: argo-application-structure
- name: Argo Cd App Project Structure
  property_count: 2
  slug: argo-cd-app-project-structure
- name: Argo Cd Application Destination Structure
  property_count: 3
  slug: argo-cd-application-destination-structure
- name: Argo Cd Application List Structure
  property_count: 1
  slug: argo-cd-application-list-structure
- name: Argo Cd Application Source Structure
  property_count: 6
  slug: argo-cd-application-source-structure
- name: Argo Cd Application Spec Structure
  property_count: 5
  slug: argo-cd-application-spec-structure
- name: Argo Cd Application Status Structure
  property_count: 3
  slug: argo-cd-application-status-structure
- name: Argo Cd Application Structure
  property_count: 5
  slug: argo-cd-application-structure
- name: Argo Cd Cluster List Structure
  property_count: 1
  slug: argo-cd-cluster-list-structure
- name: Argo Cd Cluster Structure
  property_count: 4
  slug: argo-cd-cluster-structure
- name: Argo Cd Project List Structure
  property_count: 1
  slug: argo-cd-project-list-structure
- name: Argo Cd Repository List Structure
  property_count: 1
  slug: argo-cd-repository-list-structure
- name: Argo Cd Repository Structure
  property_count: 4
  slug: argo-cd-repository-structure
- name: Argo Cd Settings Structure
  property_count: 6
  slug: argo-cd-settings-structure
- name: Argo Cd Sync Policy Structure
  property_count: 3
  slug: argo-cd-sync-policy-structure
- name: Argo Cd Sync Request Structure
  property_count: 5
  slug: argo-cd-sync-request-structure
- name: Argo Cd Version Message Structure
  property_count: 5
  slug: argo-cd-version-message-structure
- name: Argo Rollout Structure
  property_count: 5
  slug: argo-rollout-structure
- name: Argo Workflow Structure
  property_count: 4
  slug: argo-workflow-structure
- name: Argo Workflows Arguments Structure
  property_count: 2
  slug: argo-workflows-arguments-structure
- name: Argo Workflows Artifact Structure
  property_count: 7
  slug: argo-workflows-artifact-structure
- name: Argo Workflows Cron Workflow Create Request Structure
  property_count: 3
  slug: argo-workflows-cron-workflow-create-request-structure
- name: Argo Workflows Cron Workflow List Structure
  property_count: 3
  slug: argo-workflows-cron-workflow-list-structure
- name: Argo Workflows Cron Workflow Spec Structure
  property_count: 9
  slug: argo-workflows-cron-workflow-spec-structure
- name: Argo Workflows Cron Workflow Status Structure
  property_count: 3
  slug: argo-workflows-cron-workflow-status-structure
- name: Argo Workflows Cron Workflow Structure
  property_count: 5
  slug: argo-workflows-cron-workflow-structure
- name: Argo Workflows Cron Workflow Update Request Structure
  property_count: 3
  slug: argo-workflows-cron-workflow-update-request-structure
- name: Argo Workflows Dag Task Structure
  property_count: 8
  slug: argo-workflows-dag-task-structure
- name: Argo Workflows Info Response Structure
  property_count: 2
  slug: argo-workflows-info-response-structure
- name: Argo Workflows Inputs Structure
  property_count: 2
  slug: argo-workflows-inputs-structure
- name: Argo Workflows Log Entry Structure
  property_count: 2
  slug: argo-workflows-log-entry-structure
- name: Argo Workflows Node Status Structure
  property_count: 12
  slug: argo-workflows-node-status-structure
- name: Argo Workflows Object Meta Structure
  property_count: 9
  slug: argo-workflows-object-meta-structure
- name: Argo Workflows Outputs Structure
  property_count: 4
  slug: argo-workflows-outputs-structure
- name: Argo Workflows Parameter Structure
  property_count: 6
  slug: argo-workflows-parameter-structure
- name: Argo Workflows Retry Strategy Structure
  property_count: 3
  slug: argo-workflows-retry-strategy-structure
- name: Argo Workflows Template Structure
  property_count: 13
  slug: argo-workflows-template-structure
- name: Argo Workflows Version Structure
  property_count: 8
  slug: argo-workflows-version-structure
- name: Argo Workflows Workflow Create Request Structure
  property_count: 4
  slug: argo-workflows-workflow-create-request-structure
- name: Argo Workflows Workflow List Structure
  property_count: 3
  slug: argo-workflows-workflow-list-structure
- name: Argo Workflows Workflow Resubmit Request Structure
  property_count: 3
  slug: argo-workflows-workflow-resubmit-request-structure
- name: Argo Workflows Workflow Resume Request Structure
  property_count: 3
  slug: argo-workflows-workflow-resume-request-structure
- name: Argo Workflows Workflow Retry Request Structure
  property_count: 5
  slug: argo-workflows-workflow-retry-request-structure
- name: Argo Workflows Workflow Spec Structure
  property_count: 16
  slug: argo-workflows-workflow-spec-structure
- name: Argo Workflows Workflow Status Structure
  property_count: 11
  slug: argo-workflows-workflow-status-structure
- name: Argo Workflows Workflow Step Structure
  property_count: 7
  slug: argo-workflows-workflow-step-structure
- name: Argo Workflows Workflow Stop Request Structure
  property_count: 4
  slug: argo-workflows-workflow-stop-request-structure
- name: Argo Workflows Workflow Structure
  property_count: 5
  slug: argo-workflows-workflow-structure
- name: Argo Workflows Workflow Template Create Request Structure
  property_count: 3
  slug: argo-workflows-workflow-template-create-request-structure
- name: Argo Workflows Workflow Template List Structure
  property_count: 3
  slug: argo-workflows-workflow-template-list-structure
- name: Argo Workflows Workflow Template Structure
  property_count: 4
  slug: argo-workflows-workflow-template-structure
- name: Argo Workflows Workflow Template Update Request Structure
  property_count: 3
  slug: argo-workflows-workflow-template-update-request-structure
jsonld:
- class_count: 4
  name: Argo Context
  property_count: 37
  slug: argo-context
layout: provider
modified: '2026-05-19'
name: Argo
nav: Providers
network: true
overview: 'Argo publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Events API, Applications API, Clusters API, and 22 more. Tagged areas include CNCF, CI/CD, GitOps, Kubernetes, and Open Source.


  The Argo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Argo''s developer surface includes authentication, engineering blog, support, and 32 more developer resources.'
plans:
- name: Argo Plans Pricing
  plan_count: 3
  slug: argo-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Argo Rate Limits
  slug: argo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Argo — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: argo-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Argo — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: argo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Argo API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 8
    warn: 8
  slug: argo-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Argo API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 7
  slug: argo-spectral-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 4.15
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 36
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 12.8
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 48.3
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/argo/argo-2026-06-20T172416.png
security:
- kind: authentication
  name: Argo Authentication
  slug: argo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Argo Domain Security
  slug: argo-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: argo-create-and-sync-application
  slug: argo-create-and-sync-application
  url: https://artifacts.apis.io/argo/skills/argo-create-and-sync-application.md
- name: argo-project-management
  slug: argo-project-management
  url: https://artifacts.apis.io/argo/skills/argo-project-management.md
slug: argo
tags:
- CNCF
- CI/CD
- GitOps
- Kubernetes
- Open Source
- Progressive Delivery
- Workflow Engine
- Cloud-Native
- Graduated
use_cases:
- description: Combine Argo CD and Argo Workflows for a complete Git-driven DevOps platform on Kubernetes.
  name: GitOps Platform
- description: Use Argo Workflows to orchestrate multi-step ML training, evaluation, and deployment pipelines.
  name: Machine Learning Pipelines
- description: Use Argo Events to trigger workflows based on webhooks, schedules, messaging, and cloud events.
  name: Event-Driven Automation
- description: Use Argo Rollouts for safe canary and blue-green deployments with automated analysis and rollback.
  name: Progressive Delivery
- description: Build complete CI/CD pipelines natively on Kubernetes using Argo Workflows and Argo CD together.
  name: CI/CD on Kubernetes
website: https://argoproj.github.io/
---
