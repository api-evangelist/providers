---
access_model:
  confidence: high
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
  - sandbox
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
    cli: half
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 2
  name: Feldera Agentic Access
  operation_count: 60
  slug: feldera-agentic-access
  summary_line: 60 operations · 26 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Input Connectors API from Feldera — 5 operation(s) for input connectors.
  name: Feldera Input Connectors API
  phrasing_intents:
  - id: completion_status
    intent: Check whether an ingress batch was fully processed
    question: Has the data I pushed to my pipeline finished being processed?
  - id: http_input
    intent: Push data into a pipeline table
    question: How do I send CSV or JSON data into a Feldera pipeline table?
  - id: completion_token
    intent: Get a completion token for an input connector
    question: How do I get a token to check when an input connector's data is fully processed?
  - id: get_pipeline_input_connector_status
    intent: Get an input connector's status
    question: Is my input connector running or paused?
  - id: post_pipeline_input_connector_action
    intent: Start or pause an input connector
    question: How do I pause an input connector so it stops fetching data?
  phrasing_ops: 5
  slug: feldera-input-connectors-api
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Metrics & Debugging API from Feldera — 15 operation(s) for metrics & debugging.
  name: Feldera Metrics & Debugging API
  phrasing_intents:
  - id: get_metrics
    intent: List metrics for all pipelines
    question: How do I see metrics for every pipeline in my tenant?
  - id: get_pipeline_circuit_json_profile
    intent: Get a pipeline's circuit profile as JSON
    question: Can I get a pipeline's circuit performance profile as JSON?
  - id: get_pipeline_circuit_profile
    intent: Get a pipeline's circuit performance profile
    question: What does the circuit performance profile of a pipeline show?
  - id: clock_advance
    intent: Advance a pipeline's clock
    question: How do I move a pipeline's NOW() forward by a set amount?
  - id: get_pipeline_dataflow_graph
    intent: Get a pipeline's dataflow graph
    question: What does the compiled dataflow graph of my pipeline look like?
  - id: list_pipeline_events
    intent: List a pipeline's monitor events
    question: What health events has my pipeline generated recently?
  - id: get_pipeline_event
    intent: Get one pipeline monitor event
    question: Can I fetch a single pipeline health event by its ID?
  - id: get_pipeline_heap_profile
    intent: Get a pipeline's heap profile
    question: How much memory is a pipeline using, as a heap profile?
  phrasing_ops: 16
  slug: feldera-metrics-debugging-api
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Output Connectors API from Feldera — 2 operation(s) for output connectors.
  name: Feldera Output Connectors API
  phrasing_intents:
  - id: http_output
    intent: Subscribe a view to an HTTP stream
    question: How do I stream changes from a SQL view to an HTTP endpoint?
  - id: get_pipeline_output_connector_status
    intent: Get an output connector's status
    question: Is my output connector connected and sending data?
  phrasing_ops: 2
  slug: feldera-output-connectors-api
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Pipeline CRUD API from Feldera — 2 operation(s) for pipeline crud.
  name: Feldera Pipeline CRUD API
  phrasing_intents:
  - id: list_pipelines
    intent: List data pipelines
    question: Which SQL data pipelines have I created?
  - id: post_pipeline
    intent: Create a data pipeline
    question: How do I create a pipeline from a SQL program?
  - id: get_pipeline
    intent: Get a data pipeline
    question: What SQL program and runtime config does one pipeline have?
  - id: put_pipeline
    intent: Create or replace a pipeline
    question: How do I fully replace a pipeline's program code?
  - id: delete_pipeline
    intent: Delete a data pipeline
    question: How do I delete a pipeline I no longer need?
  - id: patch_pipeline
    intent: Partially update a pipeline
    question: How do I change just the tags on an existing pipeline?
  phrasing_ops: 6
  slug: feldera-pipeline-crud-api
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Pipeline Lifecycle API from Feldera — 20 operation(s) for pipeline lifecycle.
  name: Feldera Pipeline Lifecycle API
  phrasing_intents:
  - id: post_pipeline_activate
    intent: Activate a standby pipeline
    question: How do I start a pipeline that is in standby mode?
  - id: post_pipeline_approve
    intent: Approve a pipeline's bootstrap
    question: How do I let a pipeline proceed with bootstrapping after it was modified?
  - id: checkpoint_pipeline
    intent: Take a checkpoint now
    question: How do I trigger a checkpoint on a running or paused pipeline?
  - id: sync_checkpoint
    intent: Sync checkpoints to object storage
    question: How do I push a pipeline's latest checkpoints to S3?
  - id: get_checkpoint_sync_status
    intent: Check object store checkpoint sync status
    question: Has the checkpoint sync to object storage finished?
  - id: get_checkpoint_status
    intent: Check a pipeline's checkpoint progress
    question: Is the checkpoint on my pipeline still in progress?
  - id: get_checkpoints
    intent: List a pipeline's local checkpoints
    question: What checkpoints has my pipeline made locally?
  - id: get_remote_checkpoints
    intent: List checkpoints in object storage
    question: Which checkpoints are available in my pipeline's object storage?
  phrasing_ops: 20
  slug: feldera-pipeline-lifecycle-api
- baseURL: https://try.feldera.com
  baseurl_source: declared
  description: The Platform API from Feldera — 9 operation(s) for platform.
  name: Feldera Platform API
  phrasing_intents:
  - id: get_config_authentication
    intent: Get the authentication provider config
    question: Which authentication provider is configured for my Feldera cluster?
  - id: list_api_keys
    intent: List my API keys
    question: What API keys have I created?
  - id: post_api_key
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: get_api_key
    intent: Get an API key's metadata
    question: What metadata is stored for one of my API keys?
  - id: delete_api_key
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  - id: list_cluster_events
    intent: List cluster monitor events
    question: What cluster monitor events have been recorded?
  - id: get_cluster_event
    intent: Get a cluster monitor event
    question: What happened in a specific cluster monitor event?
  - id: get_cluster_health
    intent: Check cluster health
    question: Is my Feldera cluster healthy right now?
  phrasing_ops: 11
  slug: feldera-platform-api
artifact_total: 24
collections:
- collection_type: open
  name: Feldera Input Connectors API
  slug: open-feldera-input-connectors-api
- collection_type: open
  name: Feldera Input Connectors Metrics & Debugging API
  slug: open-feldera-metrics-debugging-api
- collection_type: open
  name: Feldera Input Connectors Output Connectors API
  slug: open-feldera-output-connectors-api
- collection_type: open
  name: Feldera Input Connectors Pipeline CRUD API
  slug: open-feldera-pipeline-crud-api
- collection_type: open
  name: Feldera Input Connectors Pipeline Lifecycle API
  slug: open-feldera-pipeline-lifecycle-api
- collection_type: open
  name: Feldera Input Connectors Platform API
  slug: open-feldera-platform-api
common:
- group: commercial
  href: https://artifacts.apis.io/feldera/plans/feldera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feldera-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/feldera/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.feldera.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feldera.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.feldera.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feldera.com/get-started
- group: auth
  href: https://artifacts.apis.io/feldera/authentication/feldera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feldera-authentication.yml
- group: docs
  href: https://artifacts.apis.io/feldera/openapi/_original/feldera-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/feldera-openapi-original.json
- group: other
  href: https://artifacts.apis.io/feldera/overlays/feldera-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/feldera-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/feldera/conventions/feldera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feldera-conventions.yml
- group: design
  href: https://artifacts.apis.io/feldera/errors/feldera-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/feldera-error-codes.yml
- group: design
  href: https://artifacts.apis.io/feldera/data-model/feldera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feldera-data-model.yml
- group: build
  href: https://artifacts.apis.io/feldera/packages/feldera-packages.yml
  title: ''
  type: Packages
  url: packages/feldera-packages.yml
- group: build
  href: https://artifacts.apis.io/feldera/packages/feldera-packages.yml
  title: ''
  type: SDKs
  url: packages/feldera-packages.yml
- group: build
  href: https://artifacts.apis.io/feldera/cli/feldera-cli.yml
  title: ''
  type: CLI
  url: cli/feldera-cli.yml
- group: agent
  href: https://artifacts.apis.io/feldera/mcp/feldera-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/feldera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/feldera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/feldera/llms/feldera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feldera-llms.txt
- group: agent
  href: https://artifacts.apis.io/feldera/agentic-access/feldera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feldera-agentic-access.yml
- group: start
  href: https://artifacts.apis.io/feldera/sandbox/feldera-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/feldera-sandbox.yml
- group: design
  href: https://artifacts.apis.io/feldera/lifecycle/feldera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/feldera-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://feldera.statuspage.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.feldera.com/changelog
- group: operate
  href: https://artifacts.apis.io/feldera/changelog/feldera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feldera-changelog.yml
- group: design
  href: https://artifacts.apis.io/feldera/conformance/feldera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feldera-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.feldera.com
- group: auth
  href: https://artifacts.apis.io/feldera/security/feldera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/feldera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/feldera/security/feldera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feldera-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.feldera.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feldera
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/felderacommunity/shared_invite/zt-3vf3n5dj5-HJuC1DFFY2wE1_AZUyNxqw
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feldera.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://try.feldera.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feldera.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feldera.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.feldera.com
- group: operate
  href: https://artifacts.apis.io/feldera/deprecation/feldera-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/feldera-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/feldera/feldera-skills
created: '2026-07-17'
description: Feldera is an incremental compute engine for running complex SQL data pipelines in real time. Rather than reprocessing entire datasets, it updates materialized views proportionally to the changes in the input data, delivering low-latency, low-cost results for use cases such as fraud detection, feature engineering, change data capture, and real-time dashboards. Feldera is built on the DBSP incremental computation theory and is available as an open-source engine, a self-hosted enterprise platform, and a hosted online sandbox (try.feldera.com). Developers define pipelines as SQL programs with input/output connectors and manage them through the Feldera REST API, a Python client, and the fda CLI. Backed by Costanoa Ventures.
finops:
- has_sources: true
  method: derived
  name: Feldera Finops
  primary_unit: ''
  service_category: ''
  slug: feldera-finops
  template: true
image: https://cdn.sanity.io/images/nlte859i/production/1c2e10b5e5fe2946c6c16f7b4a0790214f186c81-1280x640.png
layout: provider
modified: '2026-07-19'
name: Feldera
nav: Providers
network: true
overview: 'Feldera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Input Connectors API, Metrics & Debugging API, Output Connectors API, and 3 more. Tagged areas include Company, Data Infrastructure, Streaming, SQL, and Incremental View Maintenance.


  The Feldera catalog on APIs.io includes 1 Spectral governance ruleset.


  Feldera''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, sandbox, changelog, and 31 more developer resources.'
plans:
- name: Feldera Plans Pricing
  plan_count: 2
  slug: feldera-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Feldera API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 11
  slug: feldera-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.9
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 57.2
    developer_ergonomics: 87.2
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/feldera/feldera-2026-07-25T214327.png
security:
- kind: authentication
  name: Feldera Authentication
  slug: feldera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Feldera Domain Security
  slug: feldera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Feldera Trust Center
  slug: feldera-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: deploy-pipeline
  slug: feldera-deploy-pipeline
  url: https://artifacts.apis.io/feldera/skills/feldera-deploy-pipeline.md
- name: feldera-docs
  slug: feldera-feldera-docs
  url: https://artifacts.apis.io/feldera/skills/feldera-feldera-docs.md
- name: felderize
  slug: feldera-felderize
  url: https://artifacts.apis.io/feldera/skills/feldera-felderize.md
- name: install-fda
  slug: feldera-install-fda
  url: https://artifacts.apis.io/feldera/skills/feldera-install-fda.md
- name: install-feldera
  slug: feldera-install-feldera
  url: https://artifacts.apis.io/feldera/skills/feldera-install-feldera.md
slug: feldera
tags:
- Company
- Data Infrastructure
- Streaming
- SQL
- Incremental View Maintenance
- Real-Time Analytics
- Change Data Capture
- Materialized Views
- Data Pipeline
website: https://www.feldera.com
---
