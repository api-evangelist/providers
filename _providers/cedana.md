---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Cedana Agentic Access
  operation_count: 141
  slug: cedana-agentic-access
  summary_line: 141 operations · 48 acting
api_count: 1
apis:
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for actions
  name: Cedana Actions API
  slug: cedana-actions-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for actions (Slurm)
  name: Cedana Actions (Slurm) API
  slug: cedana-actions-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for checkpoints
  name: Cedana Checkpoints API
  slug: cedana-checkpoints-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for checkpoints (Slurm)
  name: Cedana Checkpoints (Slurm) API
  slug: cedana-checkpoints-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for cloud bursting
  name: Cedana Cloud Bursting API
  slug: cedana-cloud-bursting-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for clusters
  name: Cedana Clusters API
  slug: cedana-clusters-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for clusters (Slurm)
  name: Cedana Clusters (Slurm) API
  slug: cedana-clusters-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for events
  name: Cedana Events API
  slug: cedana-events-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for events (Slurm)
  name: Cedana Events (Slurm) API
  slug: cedana-events-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for files
  name: Cedana Files API
  slug: cedana-files-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API liveness check
  name: Cedana Health API
  slug: cedana-health-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for hosts
  name: Cedana Hosts API
  slug: cedana-hosts-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for legacy jobs
  name: Cedana Jobs API
  slug: cedana-jobs-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for jobs (Slurm)
  name: Cedana Jobs (Slurm) API
  slug: cedana-jobs-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for metrics
  name: Cedana Metrics API
  slug: cedana-metrics-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for nodes (Slurm)
  name: Cedana Nodes (Slurm) API
  slug: cedana-nodes-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for Otel credentials
  name: Cedana Otel API
  slug: cedana-otel-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for partitions (Slurm)
  name: Cedana Partitions (Slurm) API
  slug: cedana-partitions-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for plugin distribution
  name: Cedana Plugins API
  slug: cedana-plugins-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for policies
  name: Cedana Policy API
  slug: cedana-policy-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for policies (Slurm)
  name: Cedana Policy (Slurm) API
  slug: cedana-policy-slurm-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for instance type pricing
  name: Cedana Pricing API
  slug: cedana-pricing-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for resources
  name: Cedana Resources API
  slug: cedana-resources-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for restore events
  name: Cedana Restore Events API
  slug: cedana-restore-events-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for restores
  name: Cedana Restores API
  slug: cedana-restores-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API for service discovery
  name: Cedana Service API
  slug: cedana-service-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Token Factory state pushed by each cluster's spoke
  name: Cedana Token Factory API
  slug: cedana-token-factory-api
- baseURL: https://api.cedana.ai
  baseurl_source: declared
  description: Cedana API to get user information
  name: Cedana User API
  slug: cedana-user-api
artifact_total: 43
asyncapis:
- description: ''
  name: Cedana Webhooks
  slug: cedana-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cedana/agentic-access/cedana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cedana-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cedana/rules/cedana-rules.yml
  title: ''
  type: Spectral
  url: rules/cedana-rules.yml
- group: design
  href: https://artifacts.apis.io/cedana/json-ld/cedana-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cedana-context.jsonld
- group: design
  href: https://artifacts.apis.io/cedana/vocabulary/cedana-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cedana-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cedana/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cedana/asyncapi/cedana-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cedana-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cedana/data-model/cedana-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cedana-data-model.yml
- group: design
  href: https://artifacts.apis.io/cedana/errors/cedana-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cedana-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cedana/conformance/cedana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cedana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cedana/llms/cedana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cedana-llms.txt
- group: agent
  href: https://artifacts.apis.io/cedana/well-known/cedana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cedana-well-known.yml
- group: other
  href: https://artifacts.apis.io/cedana/hosts/cedana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cedana-hosts.yml
- group: other
  href: https://artifacts.apis.io/cedana/vendors/cedana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cedana-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cedana.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://cedana.com/product/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cedana.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://cedana.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cedana.ai/get-started/local-setup
- group: auth
  href: https://artifacts.apis.io/cedana/authentication/cedana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cedana-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cedana/security/cedana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cedana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cedana.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cedana.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ui.cedana.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cedana
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cedanacorp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cedanacorp
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://cedana.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cedana provides a compute multiplier platform for frontier inference, increasing token throughput per GPU-hour through transparent checkpointing, migration, and resume capabilities. Their technology optimizes real-time GPU virtualization, reducing cold start losses and improving utilization across fleets, enabling developers to scale AI workloads efficiently.
image: https://cedana.com/api/og/?title=Cedana+is+the+compute+multiplier+for+frontier+inference.+More+tokens+from+every+GPU-hour.&eyebrow=Checkpoint%2C+migrate%2C+and+resume&icon=cedana
json_schemas:
- name: ActionDetails
  property_count: 17
  slug: cedana-action-details
- name: Action
  property_count: 21
  slug: cedana-action
- name: CostSavingsEstimate
  property_count: 8
  slug: cedana-cost-savings-estimate
- name: NodeResponse
  property_count: 15
  slug: cedana-node-response
- name: OperationsSummary
  property_count: 13
  slug: cedana-operations-summary
- name: PodCheckpointSavings
  property_count: 25
  slug: cedana-pod-checkpoint-savings
jsonld:
- class_count: 120
  name: Cedana Context
  property_count: 387
  slug: cedana-context
layout: provider
modified: '2026-12-13'
name: Cedana
nav: Providers
network: true
overview: 'Cedana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Actions API, Actions (Slurm) API, Checkpoints API, and 25 more. Tagged areas include Company, Artificial Intelligence, Compute, GPU, and Inference.


  The Cedana catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cedana''s developer surface includes engineering blog, getting-started guide, authentication, documentation, and 22 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Cedana API Rules
  rule_count: 52
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 17
  slug: cedana-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Cedana Authentication
  slug: cedana-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cedana Domain Security
  slug: cedana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cedana-create-and-setup-cluster
  slug: cedana-create-and-setup-cluster
  url: https://artifacts.apis.io/cedana/skills/cedana-create-and-setup-cluster.md
- name: cedana-ingest-restore-events
  slug: cedana-ingest-restore-events
  url: https://artifacts.apis.io/cedana/skills/cedana-ingest-restore-events.md
- name: cedana-jobs-sync
  slug: cedana-jobs-sync
  url: https://artifacts.apis.io/cedana/skills/cedana-jobs-sync.md
slug: cedana
tags:
- Company
- Artificial Intelligence
- Compute
- GPU
- Inference
website: https://cedana.com
---
