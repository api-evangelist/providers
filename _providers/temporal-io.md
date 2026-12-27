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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 2
  name: Temporal Agentic Access
  operation_count: 17
  slug: temporal-io-agentic-access
  summary_line: 17 operations · 6 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: The gRPC OperatorService for cluster-level administration - managing custom search attributes (add/remove/list), Nexus endpoints (create/get/update/ delete/list), remote clusters, and namespace deleti
  name: Temporal Operator Service API
  slug: temporal-io-operator-service-api
- description: 'The Temporal Cloud control-plane API (CloudService) for programmatically managing Temporal Cloud resources - namespaces, users, service accounts, API keys, regions, account settings, Nexus endpoints, '
  name: Temporal Cloud Operations API
  slug: temporal-io-cloud-operations-api
- description: Temporal Nexus connects Temporal applications across namespaces and teams via named Nexus endpoints backed by synchronous and asynchronous Nexus operations. Endpoints are registered through the Operat
  name: Temporal Nexus API
  slug: temporal-io-nexus-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Cluster and system information.
  name: Temporal Cluster API
  slug: temporal-io-cluster-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Read namespace metadata (read-only subset over HTTP).
  name: Temporal Namespaces API
  slug: temporal-io-namespaces-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Cancel, terminate, and reset workflow executions.
  name: Temporal Workflow Lifecycle API
  slug: temporal-io-workflow-lifecycle-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Signal, query, and update running workflow executions.
  name: Temporal Workflow Messaging API
  slug: temporal-io-workflow-messaging-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: Start, describe, list, count, and read the history of workflow executions.
  name: Temporal Workflows API
  slug: temporal-io-workflows-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: OperatorService API defines how Temporal SDKs and other clients interact with the Temporal server to perform administrative functions like registering a search attribute or a namespace. APIs in this f
  name: Temporal Operator Service API
  slug: temporal-io-operatorservice-api
- baseURL: https://docs.temporal.io/references/api-reference
  baseurl_source: declared
  description: WorkflowService API defines how Temporal SDKs and other clients interact with the Temporal server to create and interact with workflows and activities. Users are expected to call `StartWorkflowExecuti
  name: Temporal Workflow Service API
  slug: temporal-io-workflowservice-api
artifact_total: 49
collections:
- collection_type: open
  name: Temporal HTTP Cluster API
  slug: open-temporal-io-cluster-api
- collection_type: open
  name: Temporal HTTP Cluster Namespaces API
  slug: open-temporal-io-namespaces-api
- collection_type: open
  name: Temporal HTTP Cluster Workflow Lifecycle API
  slug: open-temporal-io-workflow-lifecycle-api
- collection_type: open
  name: Temporal HTTP Cluster Workflow Messaging API
  slug: open-temporal-io-workflow-messaging-api
- collection_type: open
  name: Temporal HTTP Cluster Workflows API
  slug: open-temporal-io-workflows-api
- collection_type: open
  name: Temporal HTTP API
  slug: open-temporal-io
common:
- group: operate
  title: ''
  type: Support
  url: https://support.temporal.io/
- group: design
  href: https://artifacts.apis.io/temporal-io/rules/temporal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/temporal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/temporal-io/json-ld/temporal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/temporal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/temporal-io/vocabulary/temporal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temporal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/temporal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/temporal-io/data-model/temporal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/temporal-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/temporal-io/changelog/temporal-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/temporal-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.temporal.io/
- group: design
  href: https://artifacts.apis.io/temporal-io/errors/temporal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/temporal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/temporal-io/conformance/temporal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temporal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/temporal-io/llms/temporal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temporal-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/temporal-io/well-known/temporal-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/temporal-io-security.txt
- group: agent
  href: https://artifacts.apis.io/temporal-io/well-known/temporal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/temporal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/temporal-io/hosts/temporal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temporal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/temporal-io/integrations/temporal-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/temporal-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/temporal-io/vendors/temporal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temporal-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/temporal-io/packages/temporal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/temporal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/temporal-io/packages/temporal-io-packages.yml
  title: ''
  type: Packages
  url: packages/temporal-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://temporal.io/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.temporal.io/
- group: auth
  title: ''
  type: Security
  url: https://temporal.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.temporal.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://temporal.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://temporal.io/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://temporal.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.temporal.io/getting_started/
- group: agent
  href: https://artifacts.apis.io/temporal-io/agentic-access/temporal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temporal-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/temporal-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/temporal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/security/temporal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temporal-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/temporal-io/authentication/temporal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temporal-io-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/temporalio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/temporal-technologies
- group: company
  title: ''
  type: Website
  url: https://temporal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.temporal.io
- group: commercial
  href: https://artifacts.apis.io/temporal-io/plans/temporal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temporal-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/temporal-io/rate-limits/temporal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/temporal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/temporal-io/finops/temporal-io-finops.yml
  title: ''
  type: FinOps
  url: finops/temporal-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://temporal.io/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/temporal-io/compliance/temporal-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/temporal-io-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-design
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-serverless
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-cloud
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-ops
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-observability
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/skill-temporal-workertuning
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/claude-temporal-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/codex-temporal-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/temporalio/cursor-temporal-plugin
created: '2026-07-02'
description: 'Temporal is a durable execution platform for orchestrating long-running, fault-tolerant workflows. Its primary API surface is gRPC - the WorkflowService, OperatorService, and (on Temporal Cloud) the Cloud Operations API are defined as protobuf in github.com/temporalio/api and github.com/temporalio/cloud-api. Temporal also ships a first-party HTTP API: a grpc-gateway that maps a REST/JSON subset of the WorkflowService onto paths under /api/v1, for automation and environments where gRPC is impractical. Temporal is open source (MIT) and self-hostable, and is also available as the managed Temporal Cloud.'
finops:
- has_sources: true
  method: generated
  name: Temporal Finops
  primary_unit: ''
  service_category: Compute and Workflow Orchestration
  slug: temporal-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/temporal-io.png
json_schemas:
- name: CreateNexusEndpointRequest
  property_count: 1
  slug: temporal-io-create-nexus-endpoint-request
- name: CreateNexusEndpointResponse
  property_count: 1
  slug: temporal-io-create-nexus-endpoint-response
- name: DescribeTaskQueueResponse
  property_count: 10
  slug: temporal-io-describe-task-queue-response
- name: DescribeWorkflowExecutionResponse
  property_count: 2
  slug: temporal-io-describe-workflow-execution-response
- name: GetWorkflowExecutionHistoryResponse
  property_count: 3
  slug: temporal-io-get-workflow-execution-history-response
- name: ListNexusEndpointsResponse
  property_count: 2
  slug: temporal-io-list-nexus-endpoints-response
- name: ListSearchAttributesResponse
  property_count: 3
  slug: temporal-io-list-search-attributes-response
- name: ListWorkflowExecutionsResponse
  property_count: 2
  slug: temporal-io-list-workflow-executions-response
- name: QueryWorkflowRequest
  property_count: 2
  slug: temporal-io-query-workflow-request
- name: QueryWorkflowResponse
  property_count: 2
  slug: temporal-io-query-workflow-response
- name: SignalWithStartWorkflowExecutionRequest
  property_count: 26
  slug: temporal-io-signal-with-start-workflow-execution-request
- name: SignalWorkflowExecutionRequest
  property_count: 4
  slug: temporal-io-signal-workflow-execution-request
- name: StartActivityExecutionRequest
  property_count: 24
  slug: temporal-io-start-activity-execution-request
- name: StartBatchOperationRequest
  property_count: 22
  slug: temporal-io-start-batch-operation-request
- name: StartNexusOperationExecutionRequest
  property_count: 19
  slug: temporal-io-start-nexus-operation-execution-request
- name: StartWorkflowExecutionRequest
  property_count: 10
  slug: temporal-io-start-workflow-execution-request
- name: StartWorkflowExecutionResponse
  property_count: 1
  slug: temporal-io-start-workflow-execution-response
- name: TerminateWorkflowExecutionRequest
  property_count: 4
  slug: temporal-io-terminate-workflow-execution-request
- name: UpdateNexusEndpointRequest
  property_count: 3
  slug: temporal-io-update-nexus-endpoint-request
- name: UpdateNexusEndpointResponse
  property_count: 1
  slug: temporal-io-update-nexus-endpoint-response
jsonld:
- class_count: 120
  name: Temporal Io Context
  property_count: 230
  slug: temporal-io-context
layout: provider
modified: '2026-07-02'
name: Temporal
nav: Providers
network: true
overview: 'Temporal publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cluster API, Namespaces API, Workflow Lifecycle API, and 7 more. Tagged areas include Durable Execution, Workflow Orchestration, gRPC, Workflows, and Open Source.


  The Temporal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Temporal''s developer surface includes support, changelog, pricing, getting-started guide, authentication, documentation, engineering blog, and 42 more developer resources.'
plans:
- name: Temporal Plans Pricing
  plan_count: 5
  slug: temporal-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Temporal Rate Limits
  slug: temporal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Temporal API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 7
  slug: temporal-io-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.02
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 59.3
    developer_ergonomics: 49.4
    discoverability: 91.1
    operational_transparency: 50.0
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 71.4
      derived: 1
      marker_coverage: 14.3
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/temporal-io/temporal-io-2026-09-02T163040.png
security:
- kind: authentication
  name: Temporal Authentication
  slug: temporal-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Temporal Domain Security
  slug: temporal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Temporal Vulnerability Disclosure
  slug: temporal-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Temporal Trust Center
  slug: temporal-io-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 3
skills:
- name: temporal-io-manage-nexus-endpoint
  slug: temporal-io-manage-nexus-endpoint
  url: https://artifacts.apis.io/temporal-io/skills/temporal-io-manage-nexus-endpoint.md
- name: temporal-io-start-and-poll-activity
  slug: temporal-io-start-and-poll-activity
  url: https://artifacts.apis.io/temporal-io/skills/temporal-io-start-and-poll-activity.md
- name: temporal-io-workflow-lifecycle-management
  slug: temporal-io-workflow-lifecycle-management
  url: https://artifacts.apis.io/temporal-io/skills/temporal-io-workflow-lifecycle-management.md
slug: temporal-io
tags:
- Durable Execution
- Workflow Orchestration
- gRPC
- Workflows
- Open Source
- Temporal Cloud
- Workflow Automation
website: https://temporal.io/
---
