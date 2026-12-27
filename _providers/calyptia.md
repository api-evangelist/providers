---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - '{''url'': ''https://calyptia.com/'', ''status'': 302, ''note'': ''declared website redirects to https://chronosphere.io/ — a different registrable domain (calyptia.com -> chronosphere.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 92
  human_in_the_loop: 0
  name: Calyptia Agentic Access
  operation_count: 149
  slug: calyptia-agentic-access
  summary_line: 149 operations · 92 acting
api_count: 1
apis:
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Bucket API from Calyptia — 2 operation(s) for bucket.
  name: Calyptia Bucket API
  slug: calyptia-bucket-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The ClassicDashboard API from Calyptia — 2 operation(s) for classicdashboard.
  name: Calyptia Classic Dashboard API
  slug: calyptia-classicdashboard-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Collection API from Calyptia — 2 operation(s) for collection.
  name: Calyptia Collection API
  slug: calyptia-collection-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Dashboard API from Calyptia — 2 operation(s) for dashboard.
  name: Calyptia Dashboard API
  slug: calyptia-dashboard-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Dataset API from Calyptia — 2 operation(s) for dataset.
  name: Calyptia Dataset API
  slug: calyptia-dataset-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The DerivedLabel API from Calyptia — 2 operation(s) for derivedlabel.
  name: Calyptia Derived Label API
  slug: calyptia-derivedlabel-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The DerivedMetric API from Calyptia — 2 operation(s) for derivedmetric.
  name: Calyptia Derived Metric API
  slug: calyptia-derivedmetric-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The DropRule API from Calyptia — 2 operation(s) for droprule.
  name: Calyptia Drop Rule API
  slug: calyptia-droprule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The GcpMetricsIntegration API from Calyptia — 2 operation(s) for gcpmetricsintegration.
  name: Calyptia Gcp Metrics Integration API
  slug: calyptia-gcpmetricsintegration-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The LogAllocationConfig API from Calyptia — 1 operation(s) for logallocationconfig.
  name: Calyptia Log Allocation Config API
  slug: calyptia-logallocationconfig-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The LogIngestConfig API from Calyptia — 1 operation(s) for logingestconfig.
  name: Calyptia Log Ingest Config API
  slug: calyptia-logingestconfig-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The LogScaleAction API from Calyptia — 2 operation(s) for logscaleaction.
  name: Calyptia Log Scale Action API
  slug: calyptia-logscaleaction-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The LogScaleAlert API from Calyptia — 2 operation(s) for logscalealert.
  name: Calyptia Log Scale Alert API
  slug: calyptia-logscalealert-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The MappingRule API from Calyptia — 2 operation(s) for mappingrule.
  name: Calyptia Mapping Rule API
  slug: calyptia-mappingrule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Monitor API from Calyptia — 2 operation(s) for monitor.
  name: Calyptia Monitor API
  slug: calyptia-monitor-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The MutingRule API from Calyptia — 2 operation(s) for mutingrule.
  name: Calyptia Muting Rule API
  slug: calyptia-mutingrule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Notifier API from Calyptia — 2 operation(s) for notifier.
  name: Calyptia Notifier API
  slug: calyptia-notifier-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The OtelMetricsIngestion API from Calyptia — 1 operation(s) for otelmetricsingestion.
  name: Calyptia Otel Metrics Ingestion API
  slug: calyptia-otelmetricsingestion-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The RecordingRule API from Calyptia — 2 operation(s) for recordingrule.
  name: Calyptia Recording Rule API
  slug: calyptia-recordingrule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The RollupRule API from Calyptia — 2 operation(s) for rolluprule.
  name: Calyptia Rollup Rule API
  slug: calyptia-rolluprule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Service API from Calyptia — 1 operation(s) for service.
  name: Calyptia Service API
  slug: calyptia-service-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The SLO API from Calyptia — 2 operation(s) for slo.
  name: Calyptia SLO API
  slug: calyptia-slo-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Team API from Calyptia — 2 operation(s) for team.
  name: Calyptia Team API
  slug: calyptia-team-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The TraceBehavior API from Calyptia — 2 operation(s) for tracebehavior.
  name: Calyptia Trace Behavior API
  slug: calyptia-tracebehavior-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The TraceBehaviorConfig API from Calyptia — 1 operation(s) for tracebehaviorconfig.
  name: Calyptia Trace Behavior Config API
  slug: calyptia-tracebehaviorconfig-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The TraceJaegerRemoteSamplingStrategy API from Calyptia — 2 operation(s) for tracejaegerremotesamplingstrategy.
  name: Calyptia Trace Jaeger Remote Sampling Strategy API
  slug: calyptia-tracejaegerremotesamplingstrategy-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The TraceMetricsRule API from Calyptia — 2 operation(s) for tracemetricsrule.
  name: Calyptia Trace Metrics Rule API
  slug: calyptia-tracemetricsrule-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The TraceTailSamplingRules API from Calyptia — 1 operation(s) for tracetailsamplingrules.
  name: Calyptia Trace Tail Sampling Rules API
  slug: calyptia-tracetailsamplingrules-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Grafana Dashboard API from Calyptia — 2 operation(s) for grafana dashboard.
  name: Calyptia Grafana Dashboard API
  slug: calyptia-grafana-dashboard-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Notification Policy API from Calyptia — 2 operation(s) for notification policy.
  name: Calyptia Notification Policy API
  slug: calyptia-notification-policy-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Resource Pools API from Calyptia — 1 operation(s) for resource pools.
  name: Calyptia Resource Pools API
  slug: calyptia-resource-pools-api
- baseURL: https://cloud-api.calyptia.com
  baseurl_source: declared
  description: The Service Account API from Calyptia — 2 operation(s) for service account.
  name: Calyptia Service Account API
  slug: calyptia-service-account-api
artifact_total: 81
collections:
- collection_type: open
  name: Calyptia Cloud agent API
  slug: open-calyptia-agent-api
- collection_type: open
  name: Calyptia Cloud agent agent_config API
  slug: open-calyptia-agent-config-api
- collection_type: open
  name: Calyptia Cloud agent agent_error API
  slug: open-calyptia-agent-error-api
- collection_type: open
  name: Calyptia Cloud agent aggregator API
  slug: open-calyptia-aggregator-api
- collection_type: open
  name: Calyptia Cloud agent audit_log API
  slug: open-calyptia-audit-log-api
- collection_type: open
  name: Calyptia Cloud agent aws_marketplace API
  slug: open-calyptia-aws-marketplace-api
- collection_type: open
  name: Calyptia Cloud agent cluster_object API
  slug: open-calyptia-cluster-object-api
- collection_type: open
  name: Calyptia Cloud agent cluster_object_regex API
  slug: open-calyptia-cluster-object-regex-api
- collection_type: open
  name: Calyptia Cloud agent config_section API
  slug: open-calyptia-config-section-api
- collection_type: open
  name: Calyptia Cloud agent config_validator API
  slug: open-calyptia-config-validator-api
- collection_type: open
  name: Calyptia Cloud agent config_validator_v2 API
  slug: open-calyptia-config-validator-v2-api
- collection_type: open
  name: Calyptia Cloud agent core_instance API
  slug: open-calyptia-core-instance-api
- collection_type: open
  name: Calyptia Cloud agent core_instance_check API
  slug: open-calyptia-core-instance-check-api
- collection_type: open
  name: Calyptia Cloud agent core_instance_file API
  slug: open-calyptia-core-instance-file-api
- collection_type: open
  name: Calyptia Cloud agent core_instance_secret API
  slug: open-calyptia-core-instance-secret-api
- collection_type: open
  name: Calyptia Cloud agent environment API
  slug: open-calyptia-environment-api
- collection_type: open
  name: Calyptia Cloud agent fleet API
  slug: open-calyptia-fleet-api
- collection_type: open
  name: Calyptia Cloud agent invitation API
  slug: open-calyptia-invitation-api
- collection_type: open
  name: Calyptia Cloud agent membership API
  slug: open-calyptia-membership-api
- collection_type: open
  name: Calyptia Cloud agent metric API
  slug: open-calyptia-metric-api
- collection_type: open
  name: Calyptia Cloud agent pipeline API
  slug: open-calyptia-pipeline-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_check API
  slug: open-calyptia-pipeline-check-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_cluster_objects API
  slug: open-calyptia-pipeline-cluster-objects-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_config API
  slug: open-calyptia-pipeline-config-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_file API
  slug: open-calyptia-pipeline-file-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_log API
  slug: open-calyptia-pipeline-log-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_metadata API
  slug: open-calyptia-pipeline-metadata-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_port API
  slug: open-calyptia-pipeline-port-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_secret API
  slug: open-calyptia-pipeline-secret-api
- collection_type: open
  name: Calyptia Cloud agent pipeline_status API
  slug: open-calyptia-pipeline-status-api
- collection_type: open
  name: Calyptia Cloud agent processing_rule API
  slug: open-calyptia-processing-rule-api
- collection_type: open
  name: Calyptia Cloud agent processing_rule_template API
  slug: open-calyptia-processing-rule-template-api
- collection_type: open
  name: Calyptia Cloud agent project API
  slug: open-calyptia-project-api
- collection_type: open
  name: Calyptia Cloud agent resource_profile API
  slug: open-calyptia-resource-profile-api
- collection_type: open
  name: Calyptia Cloud agent saml_mapping API
  slug: open-calyptia-saml-mapping-api
- collection_type: open
  name: Calyptia Cloud agent search API
  slug: open-calyptia-search-api
- collection_type: open
  name: Calyptia Cloud agent sidecar API
  slug: open-calyptia-sidecar-api
- collection_type: open
  name: Calyptia Cloud agent token API
  slug: open-calyptia-token-api
- collection_type: open
  name: Calyptia Cloud agent trace_record API
  slug: open-calyptia-trace-record-api
- collection_type: open
  name: Calyptia Cloud agent trace_session API
  slug: open-calyptia-trace-session-api
- collection_type: open
  name: Calyptia Cloud agent user API
  slug: open-calyptia-user-api
common:
- group: other
  title: Chronosphere
  type: ParentCompany
  url: https://apis.io/providers/chronosphere/
- group: other
  href: https://artifacts.apis.io/calyptia/capabilities/calyptia-capability-edges.yml
  title: Calyptia Business Capability Map
  type: CapabilityMap
  url: capabilities/calyptia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/calyptia/overlays/calyptia-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/calyptia-cloud-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.calyptia.com/docs/calyptia-cloud-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.calyptia.com/docs/calyptia-cloud-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.calyptia.com/docs/calyptia-cloud-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chronosphere.io/pipeline-cli/authenticate
- group: company
  title: ''
  type: Blog
  url: https://chronosphere.io/learn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/calyptia
- group: operate
  title: ''
  type: StatusPage
  url: https://status.calyptia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calyptia.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://core.calyptia.com/
- group: auth
  href: https://artifacts.apis.io/calyptia/authentication/calyptia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calyptia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/calyptia/scopes/calyptia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/calyptia-scopes.yml
- group: agent
  href: https://artifacts.apis.io/calyptia/agentic-access/calyptia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calyptia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calyptia/security/calyptia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calyptia-domain-security.yml
- group: build
  href: https://artifacts.apis.io/calyptia/packages/calyptia-packages.yml
  title: ''
  type: Packages
  url: packages/calyptia-packages.yml
- group: build
  href: https://artifacts.apis.io/calyptia/packages/calyptia-packages.yml
  title: ''
  type: SDKs
  url: packages/calyptia-packages.yml
- group: build
  href: https://artifacts.apis.io/calyptia/cli/calyptia-cli.yml
  title: ''
  type: CLI
  url: cli/calyptia-cli.yml
- group: agent
  href: https://artifacts.apis.io/calyptia/well-known/calyptia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calyptia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/calyptia/mcp/calyptia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/calyptia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/calyptia/llms/calyptia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calyptia-llms.txt
- group: design
  href: https://artifacts.apis.io/calyptia/conformance/calyptia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calyptia-conformance.yml
- group: design
  href: https://artifacts.apis.io/calyptia/errors/calyptia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calyptia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calyptia/lifecycle/calyptia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/calyptia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/calyptia/conventions/calyptia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/calyptia-conventions.yml
- group: operate
  href: https://artifacts.apis.io/calyptia/changelog/calyptia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/calyptia-changelog.yml
- group: design
  href: https://artifacts.apis.io/calyptia/data-model/calyptia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/calyptia-data-model.yml
- group: agent
  href: https://artifacts.apis.io/calyptia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://calyptia.com/
created: '2026-07-17'
description: Calyptia builds Calyptia Cloud (Telemetry Pipeline) and Calyptia Core, a commercial management plane for Fluent Bit — the widely deployed open-source agent and processor for logs, metrics and traces. The Calyptia Cloud API lets teams create and operate core instances, telemetry pipelines, agent fleets, processing rules and live trace sessions programmatically, authenticated with project API tokens. Calyptia was founded by the creators of Fluent Bit and Fluentd and was acquired by Chronosphere in 2024; calyptia.com and the product docs now route to chronosphere.io, but the Calyptia Cloud API (cloud-api.calyptia.com), its API reference, status page, Go client and the `calyptia` CLI remain live and actively released. Backed by Sierra Ventures.
image: https://avatars.githubusercontent.com/u/69334719?v=4
layout: provider
modified: '2026-07-18'
name: Calyptia
nav: Providers
network: true
overview: 'Calyptia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Bucket API, Classic Dashboard API, Collection API, and 29 more. Tagged areas include Company, Infrastructure, Observability, Telemetry, and Logging.


  The Calyptia catalog on APIs.io includes 1 Spectral governance ruleset.


  Calyptia''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, CLI, changelog, and 23 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Calyptia API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 4
  slug: calyptia-rules
scopes:
- name: Calyptia Scopes
  scope_count: 6
  slug: calyptia-scopes
  summary_line: 6 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 50.8
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/calyptia/calyptia-2026-07-25T204254.png
security:
- kind: authentication
  name: Calyptia Authentication
  slug: calyptia-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Calyptia Domain Security
  slug: calyptia-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Deploy a Calyptia telemetry pipeline
  slug: calyptia-deploy-pipeline
  url: https://artifacts.apis.io/calyptia/skills/calyptia-deploy-pipeline.md
- name: Manage a Calyptia agent fleet
  slug: calyptia-manage-fleet
  url: https://artifacts.apis.io/calyptia/skills/calyptia-manage-fleet.md
- name: Live-trace a Calyptia pipeline
  slug: calyptia-trace-pipeline
  url: https://artifacts.apis.io/calyptia/skills/calyptia-trace-pipeline.md
slug: calyptia
tags:
- Company
- Infrastructure
- Observability
- Telemetry
- Logging
- Fluent Bit
- Data Pipeline
- Kubernetes
- DevOps
website: https://calyptia.com/
---
