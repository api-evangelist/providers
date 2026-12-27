---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 19
apis:
- description: API for communicating with a Camunda 8 cluster.
  name: Camunda Platform API
  slug: camunda-platform-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Actuator API from Camunda Services — 1 operation(s) for actuator.
  name: Camunda Services Actuator API
  phrasing_intents:
  - id: post_actuator_loggers_com_azure
    intent: Set the log level for com.azure
    question: How do I turn up logging for the com.azure package?
  phrasing_ops: 1
  slug: camunda-services-actuator-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Auth API from Camunda Services — 1 operation(s) for auth.
  name: Camunda Services Auth API
  phrasing_intents:
  - id: post_auth_realms_camunda_platform_protocol_openid_connect_token
    intent: Get an access token for the camunda-platform realm
    question: How do I get an access token for the camunda-platform realm?
  phrasing_ops: 1
  slug: camunda-services-auth-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Camunda Services API API from Camunda Services — 1 operation(s) for camunda services api.
  name: Camunda Services Camunda Services API
  phrasing_intents:
  - id: get
    intent: Get the Camunda Services root
    question: What does the Camunda Services root endpoint return?
  phrasing_ops: 1
  slug: camunda-services-camunda-services-api-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Cluster API from Camunda Services — 1 operation(s) for cluster.
  name: Camunda Services Cluster API
  phrasing_intents:
  - id: get_cluster_v2_status
    intent: Check the cluster status
    question: Is the cluster up and responding?
  phrasing_ops: 1
  slug: camunda-services-cluster-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Cluster Id API from Camunda Services — 1 operation(s) for cluster id.
  name: Camunda Services Cluster Id API
  phrasing_intents:
  - id: get_CLUSTER_ID_v2
    intent: Get a cluster's v2 endpoint
    question: What does the v2 endpoint of my cluster return?
  phrasing_ops: 1
  slug: camunda-services-cluster-id-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Deployments API from Camunda Services — 2 operation(s) for deployments.
  name: Camunda Services Deployments API
  phrasing_intents:
  - id: post_deployments
    intent: Deploy a BPMN file (legacy endpoint)
    question: How do I deploy a BPMN file with the older /deployments endpoint?
  - id: post_v2_deployments
    intent: Deploy a BPMN file (v2 endpoint)
    question: What is the v2 endpoint for deploying a BPMN file?
  phrasing_ops: 2
  slug: camunda-services-deployments-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Info API from Camunda Services — 1 operation(s) for info.
  name: Camunda Services Info API
  phrasing_intents:
  - id: get_api_v1_info
    intent: Get the API version and authentication info
    question: Which version of the Camunda Services API am I connected to?
  phrasing_ops: 1
  slug: camunda-services-info-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Ingestion API from Camunda Services — 1 operation(s) for ingestion.
  name: Camunda Services Ingestion API
  phrasing_intents:
  - id: post_api_ingestion_variable
    intent: Ingest a variable into a process instance
    question: How do I send a process variable from outside Camunda?
  phrasing_ops: 1
  slug: camunda-services-ingestion-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Members API from Camunda Services — 1 operation(s) for members.
  name: Camunda Services Members API
  phrasing_intents:
  - id: get_members
    intent: List members of the services organization
    question: Who are the members of the Camunda Services organization?
  phrasing_ops: 1
  slug: camunda-services-members-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Process Definitions API from Camunda Services — 1 operation(s) for process definitions.
  name: Camunda Services Process Definitions API
  phrasing_intents:
  - id: post_v1_process_definitions_search
    intent: Search process definitions
    question: How do I find process definitions by name or key?
  phrasing_ops: 1
  slug: camunda-services-process-definitions-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Process Instances API from Camunda Services — 1 operation(s) for process instances.
  name: Camunda Services Process Instances API
  phrasing_intents:
  - id: post_process_instances
    intent: Start a process instance
    question: How do I kick off a new process instance?
  phrasing_ops: 1
  slug: camunda-services-process-instances-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Public API from Camunda Services — 3 operation(s) for public.
  name: Camunda Services Public API
  phrasing_intents:
  - id: post_api_public_import
    intent: Import process entities
    question: How do I import process definitions into a collection?
  - id: post_api_public_variables_labels
    intent: Label process variables
    question: How do I label variables in a process definition?
  - id: get_api_public_publicid
    intent: Get dashboard IDs for a collection
    question: Which dashboard IDs belong to a collection?
  phrasing_ops: 3
  slug: camunda-services-public-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Readyz API from Camunda Services — 1 operation(s) for readyz.
  name: Camunda Services Readyz API
  phrasing_intents:
  - id: get_api_readyz
    intent: Check Optimize readiness
    question: Is Optimize ready to accept requests?
  phrasing_ops: 1
  slug: camunda-services-readyz-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Resources API from Camunda Services — 1 operation(s) for resources.
  name: Camunda Services Resources API
  phrasing_intents:
  - id: post_resources_resourcekey_deletion
    intent: Delete a process resource
    question: How do I delete a process resource by its key?
  phrasing_ops: 1
  slug: camunda-services-resources-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Setup API from Camunda Services — 1 operation(s) for setup.
  name: Camunda Services Setup API
  phrasing_intents:
  - id: post_v2_setup_user
    intent: Create the initial admin user
    question: How do I create the first admin user for a new Camunda cluster?
  phrasing_ops: 1
  slug: camunda-services-setup-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Topology API from Camunda Services — 1 operation(s) for topology.
  name: Camunda Services Topology API
  phrasing_intents:
  - id: get_v2_topology
    intent: Get the Camunda Services topology
    question: Which services and their topology does Camunda Services expose?
  phrasing_ops: 1
  slug: camunda-services-topology-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The User Tasks API from Camunda Services — 2 operation(s) for user tasks.
  name: Camunda Services User Tasks API
  phrasing_intents:
  - id: post_user_tasks_usertaskkey_id
    intent: Assign a user task to a user
    question: How do I assign a user task to a specific user?
  - id: post_v2_user_tasks_search
    intent: Search and filter user tasks
    question: Can I find user tasks matching a process instance or a candidate user?
  phrasing_ops: 2
  slug: camunda-services-user-tasks-api
- baseURL: https://api.cloud.camunda.io
  baseurl_source: declared
  description: The Chat Completions API from Camunda Services — 1 operation(s) for chat completions.
  name: Camunda Services Chat Completions API
  phrasing_intents:
  - id: post_v1_chat_completions
    intent: Chat with a language model
    question: How do I send a chat message to a language model?
  phrasing_ops: 1
  slug: camunda-services-chat-completions-api
artifact_total: 36
common:
- group: docs
  title: ''
  type: APIReference
  url: https://camunda.com/bpmn/reference/
- group: commercial
  href: https://artifacts.apis.io/camunda-services/plans/camunda-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/camunda-services-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/camunda-services/rules/camunda-services-rules.yml
  title: ''
  type: Spectral
  url: rules/camunda-services-rules.yml
- group: design
  href: https://artifacts.apis.io/camunda-services/json-ld/camunda-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/camunda-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/camunda-services/vocabulary/camunda-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/camunda-services-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/camunda-services/data-model/camunda-services-data-model.yml
  title: ''
  type: DataModel
  url: data-model/camunda-services-data-model.yml
- group: operate
  href: https://artifacts.apis.io/camunda-services/changelog/camunda-services-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/camunda-services-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.camunda.com/
- group: auth
  href: https://artifacts.apis.io/camunda-services/authentication/camunda-services-authentication.yml
  title: ''
  type: Authentication
  url: authentication/camunda-services-authentication.yml
- group: design
  href: https://artifacts.apis.io/camunda-services/conformance/camunda-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/camunda-services-conformance.yml
- group: agent
  href: https://artifacts.apis.io/camunda-services/llms/camunda-services-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/camunda-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/camunda-services/well-known/camunda-services-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/camunda-services-well-known.yml
- group: other
  href: https://artifacts.apis.io/camunda-services/hosts/camunda-services-hosts.yml
  title: ''
  type: Hosts
  url: hosts/camunda-services-hosts.yml
- group: other
  href: https://artifacts.apis.io/camunda-services/vendors/camunda-services-vendors.yml
  title: ''
  type: Vendors
  url: vendors/camunda-services-vendors.yml
- group: build
  href: https://artifacts.apis.io/camunda-services/packages/camunda-services-packages.yml
  title: ''
  type: SDKs
  url: packages/camunda-services-packages.yml
- group: build
  href: https://artifacts.apis.io/camunda-services/packages/camunda-services-packages.yml
  title: ''
  type: Packages
  url: packages/camunda-services-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://camunda.com/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://camunda.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://camunda.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://camunda.com/about/press/
- group: start
  title: ''
  type: Login
  url: https://community.camunda.com/accounts/login/?next=/
- group: other
  title: ''
  type: Leadership
  url: https://camunda.com/about/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/camunda
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.camunda.io/build-with-camunda/
- group: auth
  href: https://artifacts.apis.io/camunda-services/security/camunda-services-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/camunda-services-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/camunda-services/security/camunda-services-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/camunda-services-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/camunda-services/security/camunda-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/camunda-services-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://camunda.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.camunda.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.camunda.io/docs/guides/getting-started-agentic-orchestration/
- group: company
  title: ''
  type: Blog
  url: https://camunda.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://camunda.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://camunda.com/services/support/
- group: commercial
  href: https://artifacts.apis.io/camunda-services/terms/camunda-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/camunda-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/camunda-services/privacy/camunda-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/camunda-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/camunda-services/compliance/camunda-services-compliance.yml
  title: ''
  type: Attestations
  url: compliance/camunda-services-compliance.yml
- group: other
  href: https://artifacts.apis.io/camunda-services/eligibility/camunda-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/camunda-services-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/camunda-services/data-license/camunda-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/camunda-services-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://docs.camunda.io/mcp
  - status: 200
    url: https://camunda.com/
  - status: 200
    url: https://forgeglobal.com/camunda-services_stock/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Camunda Services provides an open platform for workflow and decision automation, offering the Camunda Platform to design, execute, and monitor business processes. It supports BPMN, DMN, and CMMN standards, delivering scalable solutions for enterprises and developers. The company offers cloud and self‑hosted options, extensive tooling, and a vibrant community, enabling organizations to orchestrate complex workflows efficiently.
finops:
- has_sources: true
  method: derived
  name: Camunda Services Finops
  primary_unit: ''
  service_category: ''
  slug: camunda-services-finops
  template: true
json_schemas:
- name: GetApiV1InfoResponse
  property_count: 6
  slug: camunda-services-get-api-v1-info-response
- name: GetMembersResponse
  property_count: 4
  slug: camunda-services-get-members-response
- name: PostActuatorLoggersComAzureRequest
  property_count: 1
  slug: camunda-services-post-actuator-loggers-com-azure-request
- name: PostApiIngestionVariableRequest
  property_count: 6
  slug: camunda-services-post-api-ingestion-variable-request
- name: PostApiPublicImportResponse
  property_count: 5
  slug: camunda-services-post-api-public-import-response
- name: PostApiPublicVariablesLabelsRequest
  property_count: 5
  slug: camunda-services-post-api-public-variables-labels-request
- name: PostAuthRealmsCamundaPlatformProtocolOpenidConnectTokenRespo
  property_count: 5
  slug: camunda-services-post-auth-realms-camunda-platform-protocol-openid-connect-token-respo
- name: PostV1ChatCompletionsRequest
  property_count: 2
  slug: camunda-services-post-v1-chat-completions-request
- name: PostV2SetupUserRequest
  property_count: 4
  slug: camunda-services-post-v2-setup-user-request
jsonld:
- class_count: 11
  name: Camunda Services Context
  property_count: 28
  slug: camunda-services-context
layout: provider
modified: '2026-10-06'
name: Camunda Services
nav: Providers
network: true
overview: 'Camunda Services is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including Actuator API, Auth API, Camunda Services API, and 16 more. Tagged areas include Company, Workflows, BPMN, DMN, and Automation.


  The Camunda Services catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Camunda Services'' developer surface includes API reference, changelog, authentication, documentation, getting-started guide, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Camunda Services Plans Pricing
  plan_count: 3
  slug: camunda-services-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Camunda Services API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: camunda-services-rules
score:
  band: developing
  composite: 53.9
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
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.9
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 22.0
    contract_quality: 29.4
    developer_ergonomics: 62.8
    discoverability: 69.6
    operational_transparency: 28.6
  previous_composite: 53.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 22
      marker_coverage: 100.0
      total: 22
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
screenshot: https://apis.io/screenshots/camunda-services/camunda-services-2026-11-03T123109.png
security:
- kind: authentication
  name: Camunda Services Authentication
  slug: camunda-services-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Camunda Services Domain Security
  slug: camunda-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Camunda Services Vulnerability Disclosure
  slug: camunda-services-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Camunda Services Trust Center
  slug: camunda-services-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, GDPR
slug: camunda-services
tags:
- Company
- Workflows
- BPMN
- DMN
- Automation
website: https://camunda.com
---
