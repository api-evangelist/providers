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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: HoneyHive AI Agentic Access
  operation_count: 121
  slug: honeyhive-ai-agentic-access
  summary_line: 121 operations · 72 acting
api_count: 2
apis:
- description: API reference for HoneyHive AI platform
  name: HoneyHive AI API
  slug: honeyhive-ai-api-2
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: HoneyHive AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: HoneyHive AI API
  slug: honeyhive-ai-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Define and manage alerts. Alerts evaluate event metrics on a schedule and trigger notifications when configured thresholds are crossed.
  name: HoneyHive AI Alerts API
  slug: honeyhive-ai-alerts-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Define and manage saved charts. Charts are visualizations that aggregate metrics over time with bucketing, filters, and groupings.
  name: HoneyHive AI Charts API
  slug: honeyhive-ai-charts-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Manage prompt configurations, i.e. model parameters, message templates, and response settings that can be versioned and deployed without code changes.
  name: HoneyHive AI Configurations API
  slug: honeyhive-ai-configurations-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Create fine-grained data plane API keys for a project from a provisioning flow, using an organization-rooted key that is permitted to create keys.
  name: HoneyHive AI Data Plane Api Keys API
  slug: honeyhive-ai-data-plane-api-keys-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Manage individual records inside datasets, including batch creation and mapping to source events.
  name: HoneyHive AI Datapoints API
  slug: honeyhive-ai-datapoints-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Curate collections of datapoints used as test sets for evaluations and experiments.
  name: HoneyHive AI Datasets API
  slug: honeyhive-ai-datasets-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Manage project-scoped evaluator definitions, immutable versions, publication and archival. Requires a fine-grained data plane API key.
  name: HoneyHive AI Evaluators API
  slug: honeyhive-ai-evaluators-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Read and write trace events. Events are the spans that capture every step of an AI application's execution.
  name: HoneyHive AI Events API
  slug: honeyhive-ai-events-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Run, retrieve, and compare evaluation runs to measure how prompt or configuration changes affect agent performance.
  name: HoneyHive AI Experiments API
  slug: honeyhive-ai-experiments-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: 'Create ingestion API keys for a project from a provisioning flow, using an organization-rooted data plane key that is permitted to create keys. An ingestion key is the credential an application sends '
  name: HoneyHive AI Ingestion Api Keys API
  slug: honeyhive-ai-ingestion-api-keys-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Snapshot, list, and deploy versions of a metric's definition so changes can be reviewed and rolled back without losing history.
  name: HoneyHive AI Metric Versions API
  slug: honeyhive-ai-metric-versions-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Define and run evaluators, i.e. automated quality checks that score traces against criteria like accuracy, safety, or correctness.
  name: HoneyHive AI Metrics API
  slug: honeyhive-ai-metrics-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: List an organization's members, invite people to it, set a member's roles, and remove people from it and from everything in it. Available on self-hosted deployments that do not enable an SSO group sch
  name: HoneyHive AI Org Members API
  slug: honeyhive-ai-org-members-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: 'Read and replace an organization''s templates manifest, which defines the metrics and charts that new projects start with. Each workspace gets its own copy when it is created, so a new version reaches '
  name: HoneyHive AI Org Templates API
  slug: honeyhive-ai-org-templates-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Read an organization's display name and the email domains whose users join it automatically when they sign in, and update its display name.
  name: HoneyHive AI Orgs API
  slug: honeyhive-ai-orgs-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: List a project's members, invite people to it, set a member's roles, and remove people from it. Available on self-hosted deployments that do not enable an SSO group scheme.
  name: HoneyHive AI Project Members API
  slug: honeyhive-ai-project-members-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Create and manage projects within a workspace. A project is the container for the events, datasets, evaluations, and alerts logged against it.
  name: HoneyHive AI Projects API
  slug: honeyhive-ai-projects-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Manage annotation queues for human review of traces, turning expert feedback into labeled datasets.
  name: HoneyHive AI Queues API
  slug: honeyhive-ai-queues-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Read and replace scope retention windows, or remove an override to restore inheritance. A window sets how long data is kept. The retention expiry job of the data plane that hosts the data deletes what
  name: HoneyHive AI Retention Policies API
  slug: honeyhive-ai-retention-policies-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Read and replace an organization's roles manifest, which defines its roles and the permissions each one grants. Available on self-hosted deployments only.
  name: HoneyHive AI Roles API
  slug: honeyhive-ai-roles-api
- baseURL: https://api.dp1.us.honeyhive.ai
  baseurl_source: declared
  description: Group related trace events into sessions, the top-level container for a multi-step or multi-service AI interaction.
  name: HoneyHive AI Sessions API
  slug: honeyhive-ai-sessions-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: 'Read an organization''s usage: events and computed metrics per calendar month, and current user, workspace and project counts.'
  name: HoneyHive AI Usage API
  slug: honeyhive-ai-usage-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Create and manage virtual data planes. A virtual data plane is a logical tenant boundary inside an organization, hosted on a physical cluster; several virtual data planes commonly share one cluster. W
  name: HoneyHive AI Virtual Dataplanes API
  slug: honeyhive-ai-virtual-dataplanes-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: List a workspace's members, invite people to it, set a member's roles, and remove people from it and from every project in it. Available on self-hosted deployments that do not enable an SSO group sche
  name: HoneyHive AI Workspace Members API
  slug: honeyhive-ai-workspace-members-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Read and replace a workspace's templates manifest, which defines the metrics and charts that new projects in the workspace start with.
  name: HoneyHive AI Workspace Templates API
  slug: honeyhive-ai-workspace-templates-api
- baseURL: https://api.cp.us.honeyhive.ai
  baseurl_source: declared
  description: Read and manage workspaces. A workspace groups the projects belonging to one team or environment, and owns the API keys and AI provider secrets its projects share.
  name: HoneyHive AI Workspaces API
  slug: honeyhive-ai-workspaces-api
artifact_total: 56
common:
- group: commercial
  href: https://artifacts.apis.io/honeyhive-ai/plans/honeyhive-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/honeyhive-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/honeyhive-ai/rules/honeyhive-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/honeyhive-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/honeyhive-ai/json-ld/honeyhive-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/honeyhive-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/honeyhive-ai/vocabulary/honeyhive-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/honeyhive-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/honeyhive-ai/data-model/honeyhive-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/honeyhive-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/honeyhive-ai/changelog/honeyhive-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/honeyhive-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/honeyhive-ai/conformance/honeyhive-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honeyhive-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/honeyhive-ai/llms/honeyhive-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honeyhive-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/honeyhive-ai/a2a/honeyhive-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/honeyhive-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/honeyhive-ai/well-known/honeyhive-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honeyhive-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/honeyhive-ai/hosts/honeyhive-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honeyhive-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/honeyhive-ai/vendors/honeyhive-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honeyhive-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/honeyhive-ai/packages/honeyhive-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/honeyhive-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/honeyhive-ai/packages/honeyhive-ai-packages.yml
  title: ''
  type: Packages
  url: packages/honeyhive-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.honeyhive.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honeyhive.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://honeyhive.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honeyhive.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.honeyhive.ai/v2/changelog/product
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.honeyhive.ai/v2/introduction/tracing-quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.honeyhive.ai/v2/api-reference-autogen/sessions/start-a-new-session
- group: auth
  href: https://artifacts.apis.io/honeyhive-ai/security/honeyhive-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honeyhive-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honeyhive.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.honeyhive.ai/v2/introduction/what-is-hhai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.honeyhive.ai/v2/api-reference-autogen/sessions/start-a-new-session
- group: company
  title: ''
  type: Blog
  url: https://www.honeyhive.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.honeyhive.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honeyhiveai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/honeyhiveai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/honeyhiveai/honeyhive-daemon
created: '2026-12-03'
description: HoneyHive AI, Inc. provides an Agent Observability and Evaluation Platform that helps enterprises trace, evaluate, monitor, and improve production AI agents across teams, stacks, and sensitive data environments. The platform offers detailed session logs, performance metrics, bias detection, and tools for continuous improvement, enabling secure and compliant AI deployments.
image: https://cdn.prod.website-files.com/6a676efaf625a3b5f452d2ac/6a76439046710ccac981283a_a02ac576d3e08f25d9a165a5aa375086_new-banner.png
json_schemas:
- name: CreateMetricRequest
  property_count: 15
  slug: honeyhive-ai-create-metric-request
- name: LegacyUpdateEventRequest
  property_count: 10
  slug: honeyhive-ai-legacy-update-event-request
- name: LegacyUpdateMetricRequest
  property_count: 16
  slug: honeyhive-ai-legacy-update-metric-request
- name: PatchMemberRequest
  property_count: 1
  slug: honeyhive-ai-patch-member-request
- name: PatchV1ProjectsProjectidRunsRunidRequest
  property_count: 2
  slug: honeyhive-ai-patch-v1-projects-projectid-runs-runid-request
- name: PostAlertRequest
  property_count: 11
  slug: honeyhive-ai-post-alert-request
- name: PostEventRequest
  property_count: 19
  slug: honeyhive-ai-post-event-request
- name: PostProjectRequest
  property_count: 3
  slug: honeyhive-ai-post-project-request
- name: PostSessionStartRequest
  property_count: 3
  slug: honeyhive-ai-post-session-start-request
- name: PostSessionStartResponse
  property_count: 1
  slug: honeyhive-ai-post-session-start-response
- name: PostV1ProjectsProjectidRunsRequest
  property_count: 1
  slug: honeyhive-ai-post-v1-projects-projectid-runs-request
- name: PostV1ProjectsProjectidRunsResponse
  property_count: 1
  slug: honeyhive-ai-post-v1-projects-projectid-runs-response
- name: PostVirtualDataplaneRequest
  property_count: 4
  slug: honeyhive-ai-post-virtual-dataplane-request
- name: PostWorkspaceRequest
  property_count: 4
  slug: honeyhive-ai-post-workspace-request
- name: PutRetentionPolicyRequest
  property_count: 2
  slug: honeyhive-ai-put-retention-policy-request
- name: PutV1MetricsMetricidRequest
  property_count: 2
  slug: honeyhive-ai-put-v1-metrics-metricid-request
- name: StartSessionRequest
  property_count: 13
  slug: honeyhive-ai-start-session-request
- name: UpdateMetricRequest
  property_count: 15
  slug: honeyhive-ai-update-metric-request
jsonld:
- class_count: 6
  name: Honeyhive Ai Context
  property_count: 10
  slug: honeyhive-ai-context
layout: provider
modified: '2026-12-03'
name: HoneyHive AI
nav: Providers
network: true
overview: 'HoneyHive AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Alerts API, Charts API, and 26 more. Tagged areas include Company, Artificial Intelligence, Observability, Agents, and Platform.


  The HoneyHive AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HoneyHive AI''s developer surface includes changelog, sandbox, getting-started guide, documentation, API reference, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: HoneyHive AI Plans Pricing
  plan_count: 2
  slug: honeyhive-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: HoneyHive AI API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: honeyhive-ai-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.48
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 3.7
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/honeyhive-ai/honeyhive-ai-2026-12-08T214947.png
security:
- kind: authentication
  name: HoneyHive AI Authentication
  slug: honeyhive-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HoneyHive AI Domain Security
  slug: honeyhive-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HoneyHive AI Trust Center
  slug: honeyhive-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: honeyhive-ai-compare-experiment-runs
  slug: honeyhive-ai-compare-experiment-runs
  url: https://artifacts.apis.io/honeyhive-ai/skills/honeyhive-ai-compare-experiment-runs.md
- name: honeyhive-ai-create-dataset-with-datapoints
  slug: honeyhive-ai-create-dataset-with-datapoints
  url: https://artifacts.apis.io/honeyhive-ai/skills/honeyhive-ai-create-dataset-with-datapoints.md
- name: honeyhive-ai-create-session-with-events
  slug: honeyhive-ai-create-session-with-events
  url: https://artifacts.apis.io/honeyhive-ai/skills/honeyhive-ai-create-session-with-events.md
slug: honeyhive-ai
tags:
- Company
- Artificial Intelligence
- Observability
- Agents
- Platform
website: https://www.honeyhive.ai/
---
