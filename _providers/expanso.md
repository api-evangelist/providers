---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Expanso Agentic Access
  operation_count: 20
  slug: expanso-agentic-access
  summary_line: 20 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cloud.expanso.io
  baseurl_source: declared
  description: The Ops API from Expanso — 6 operation(s) for ops.
  name: Expanso Ops API
  phrasing_intents:
  - id: agent/alive
    intent: Check whether the Bacalhau agent is alive
    question: Is my Bacalhau node up and responding?
  - id: agent/authconfig
    intent: Get the agent's OAuth2 configuration
    question: What OAuth2 settings does the agent use for authentication?
  - id: agent/config
    intent: Get the agent's current configuration
    question: What configuration is the agent running with?
  - id: agent/debug
    intent: Get debug information about the agent
    question: What is the agent currently doing right now?
  - id: agent/node
    intent: Get information about the agent node
    question: What information is available about the agent node?
  - id: agent/version
    intent: Get the agent's build version
    question: Which Bacalhau version is the agent running?
  phrasing_ops: 6
  slug: expanso-ops-api
- baseURL: https://cloud.expanso.io
  baseurl_source: declared
  description: The Orchestrator API from Expanso — 11 operation(s) for orchestrator.
  name: Expanso Orchestrator API
  phrasing_intents:
  - id: orchestrator/listJobs
    intent: List jobs in the orchestrator
    question: Which jobs are running in my orchestrator namespace?
  - id: orchestrator/putJob
    intent: Submit a job to the orchestrator
    question: How do I submit a new job to the orchestrator?
  - id: orchestrator/diffJob
    intent: Compare a job spec with an existing job
    question: What would change if I submitted this job spec under a name that already exists?
  - id: orchestrator/getJob
    intent: Get a job's details
    question: What is the current state of a particular job?
  - id: orchestrator/stopJob
    intent: Stop a running job
    question: How do I stop a job that is running in the orchestrator?
  - id: orchestrator/jobExecutions
    intent: List a job's executions
    question: Which execution runs has a job gone through?
  - id: orchestrator/listHistory
    intent: Get a job's history events
    question: What has happened to a job over time, like state changes and errors?
  - id: orchestrator/logs
    intent: Stream a job's logs over WebSocket
    question: How do I watch the output of a job as it runs?
  phrasing_ops: 14
  slug: expanso-orchestrator-api
artifact_total: 11
collections:
- collection_type: open
  name: Bacalhau Ops API
  slug: open-expanso-ops-api
- collection_type: open
  name: Bacalhau Ops Orchestrator API
  slug: open-expanso-orchestrator-api
common:
- group: commercial
  href: https://artifacts.apis.io/expanso/plans/expanso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expanso-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://expanso.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.expanso.io/
- group: other
  href: https://artifacts.apis.io/expanso/overlays/bacalhau-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bacalhau-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.expanso.io
- group: docs
  title: ''
  type: Documentation
  url: https://bacalhau.org/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://bacalhau.org/docs/cli-api/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.expanso.io/getting-started/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://expanso.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://expanso.io/help-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://expanso.io/help-center/
- group: commercial
  title: ''
  type: Pricing
  url: https://expanso.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.expanso.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expanso.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expanso.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bacalhau-project
- group: operate
  title: ''
  type: StatusPage
  url: https://status.expanso.io
- group: agent
  href: https://artifacts.apis.io/expanso/llms/expanso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expanso-llms.txt
- group: build
  href: https://artifacts.apis.io/expanso/packages/expanso-packages.yml
  title: ''
  type: Packages
  url: packages/expanso-packages.yml
- group: build
  href: https://artifacts.apis.io/expanso/packages/expanso-packages.yml
  title: ''
  type: SDKs
  url: packages/expanso-packages.yml
- group: build
  href: https://artifacts.apis.io/expanso/cli/expanso-cli.yml
  title: ''
  type: CLI
  url: cli/expanso-cli.yml
- group: operate
  href: https://artifacts.apis.io/expanso/changelog/expanso-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/expanso-changelog.yml
- group: design
  href: https://artifacts.apis.io/expanso/lifecycle/expanso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/expanso-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/expanso/security/expanso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expanso-domain-security.yml
- group: design
  href: https://artifacts.apis.io/expanso/conformance/expanso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expanso-conformance.yml
- group: agent
  href: https://artifacts.apis.io/expanso/mcp/expanso-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/expanso-mcp.yml
- group: agent
  href: https://artifacts.apis.io/expanso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/expanso/terms/expanso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/expanso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/expanso/privacy/expanso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/expanso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/expanso/eligibility/expanso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/expanso-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/expanso/data-license/expanso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/expanso-data-license.yml
created: '2026-07-17'
description: Expanso is the company behind Bacalhau, an open-source distributed compute orchestration framework that brings compute to the data by running jobs close to where data is generated across edge, on-premise, and cloud environments. Expanso Cloud is the managed platform for deploying intelligent data pipelines at the edge - filtering, transforming, and governing data (PII/GDPR compliance, lineage) before it reaches downstream platforms like Snowflake and Databricks. The Bacalhau Orchestrator API exposes job submission, execution history, results, log streaming, and node/agent management over a versioned REST interface. Expanso is backed by General Catalyst and was named Edge AI Startup of the Year 2026.
finops:
- has_sources: true
  method: derived
  name: Expanso Finops
  primary_unit: node
  service_category: ''
  slug: expanso-finops
  template: false
image: https://expanso.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Expanso
nav: Providers
network: true
overview: 'Expanso publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Ops API and Orchestrator API. Tagged areas include Company, Distributed Computing, Edge Computing, Compute Orchestration, and Data Pipeline.


  The Expanso catalog on APIs.io includes 1 Spectral governance ruleset.


  Expanso''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Expanso Plans Pricing
  plan_count: 6
  slug: expanso-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Expanso API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 5
  slug: expanso-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.34
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 37.6
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/expanso/expanso-2026-07-25T213913.png
security:
- kind: domain-security
  name: Expanso Domain Security
  slug: expanso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Inspect and manage orchestrator nodes
  slug: expanso-manage-orchestrator-nodes
  url: https://artifacts.apis.io/expanso/skills/expanso-manage-orchestrator-nodes.md
- name: Submit and monitor a distributed compute job
  slug: expanso-submit-and-monitor-job
  url: https://artifacts.apis.io/expanso/skills/expanso-submit-and-monitor-job.md
slug: expanso
tags:
- Company
- Distributed Computing
- Edge Computing
- Compute Orchestration
- Data Pipeline
- Data Governance
- Open Source
- Artificial Intelligence
- Job Orchestration
website: https://www.expanso.io/
---
