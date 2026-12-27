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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Create a Custom Data Quality Monitor API from Revefi — 1 operation(s) for create a custom data quality monitor.
  name: Revefi Create a Custom Data Quality Monitor API
  phrasing_intents:
  - id: createMonitor
    intent: Create a custom data quality monitor
    question: How do I create a custom monitor to check my data quality?
  phrasing_ops: 1
  slug: revefi-create-a-custom-data-quality-monitor-api
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Delete an existing Custom Data Quality Monitor API from Revefi — 1 operation(s) for delete an existing custom data quality monitor.
  name: Revefi Delete an existing Custom Data Quality Monitor API
  phrasing_intents:
  - id: deleteMonitor
    intent: Delete a custom data quality monitor
    question: How do I remove a custom data quality monitor I no longer need?
  phrasing_ops: 1
  slug: revefi-delete-an-existing-custom-data-quality-monitor-api
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Get Custom Data Quality Monitors API from Revefi — 1 operation(s) for get custom data quality monitors.
  name: Revefi Get Custom Data Quality Monitors API
  phrasing_intents:
  - id: getMonitors
    intent: Get custom data quality monitors
    question: How do I fetch my custom data quality monitors by id?
  phrasing_ops: 1
  slug: revefi-get-custom-data-quality-monitors-api
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Get Custom Data Quality Monitors by Artifact API from Revefi — 1 operation(s) for get custom data quality monitors by artifact.
  name: Revefi Get Custom Data Quality Monitors by Artifact API
  phrasing_intents:
  - id: getMonitorByArtifact
    intent: Get custom data quality monitors for a table
    question: Which custom data quality monitors exist for a table in a schema?
  phrasing_ops: 1
  slug: revefi-get-custom-data-quality-monitors-by-artifact-api
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Run Monitors API from Revefi — 1 operation(s) for run monitors.
  name: Revefi Run Monitors API
  phrasing_intents:
  - id: runMonitors
    intent: Run data quality monitors for tables
    question: How do I trigger data quality monitors for specific tables?
  phrasing_ops: 1
  slug: revefi-run-monitors-api
- baseURL: https://gateway.revefi.com/api/v1/
  baseurl_source: declared
  description: The Update an existing Custom Data Quality Monitor API from Revefi — 1 operation(s) for update an existing custom data quality monitor.
  name: Revefi Update an existing Custom Data Quality Monitor API
  phrasing_intents:
  - id: updateMonitor
    intent: Update a custom data quality monitor
    question: Can I change the thresholds or settings of a custom data quality monitor?
  phrasing_ops: 1
  slug: revefi-update-an-existing-custom-data-quality-monitor-api
artifact_total: 19
collections:
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor API
  slug: open-revefi-create-a-custom-data-quality-monitor-api
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor Delete an existing Custom Data Quality Monitor API
  slug: open-revefi-delete-an-existing-custom-data-quality-monitor-api
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor Get Custom Data Quality Monitors API
  slug: open-revefi-get-custom-data-quality-monitors-api
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor Get Custom Data Quality Monitors by Artifact API
  slug: open-revefi-get-custom-data-quality-monitors-by-artifact-api
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor Run Monitors API
  slug: open-revefi-run-monitors-api
- collection_type: open
  name: Data Quality Monitors Create a Custom Data Quality Monitor Update an existing Custom Data Quality Monitor API
  slug: open-revefi-update-an-existing-custom-data-quality-monitor-api
common:
- group: commercial
  href: https://artifacts.apis.io/revefi/plans/revefi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revefi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/revefi/capabilities/revefi-capability-edges.yml
  title: Revefi Business Capability Map
  type: CapabilityMap
  url: capabilities/revefi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://revefi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.revefi.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.revefi.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.revefi.com/reference/getmonitors
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.revefi.com/docs/publicapis
- group: auth
  href: https://artifacts.apis.io/revefi/authentication/revefi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revefi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/revefi/mcp/revefi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revefi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/revefi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/revefi/llms/revefi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revefi-llms.txt
- group: agent
  href: https://artifacts.apis.io/revefi/well-known/revefi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revefi-well-known.yml
- group: design
  href: https://artifacts.apis.io/revefi/conventions/revefi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/revefi/errors/revefi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/revefi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/revefi/data-model/revefi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revefi-data-model.yml
- group: other
  href: https://artifacts.apis.io/revefi/overlays/revefi-data-quality-monitors-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revefi-data-quality-monitors-overlay.yaml
- group: design
  href: https://artifacts.apis.io/revefi/lifecycle/revefi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/revefi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/revefi/conformance/revefi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revefi-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.revefi.com/docs/security-and-compliance
- group: auth
  href: https://artifacts.apis.io/revefi/security/revefi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revefi-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.revefi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revefi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.revefi.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.revefi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revefi.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revefi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.revefi.com/contact
- group: commercial
  href: https://artifacts.apis.io/revefi/terms/revefi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revefi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revefi/privacy/revefi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revefi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revefi/compliance/revefi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/revefi-compliance.yml
- group: other
  href: https://artifacts.apis.io/revefi/eligibility/revefi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revefi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/revefi/ai-preferences/revefi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/revefi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/revefi/data-license/revefi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/revefi-data-license.yml
created: '2026-07-17'
description: Revefi is an AI-powered data operations platform that delivers FinOps, observability, and optimization for modern data warehouses and AI/LLM workloads. Its zero-touch "data copilot" (Raden) autonomously monitors data quality, spend, performance, and usage across Snowflake, Databricks, BigQuery, and Redshift, extracting only metadata, query logs, and aggregated statistics (never PII). Revefi exposes a Public API for programmatically managing custom data quality monitors and a hosted Model Context Protocol (MCP) server so AI assistants can query metadata and operate on warehouse data. The company is SOC 2 Type II certified and HIPAA compliant, and is backed by Mayfield.
finops:
- has_sources: true
  method: derived
  name: Revefi Finops
  primary_unit: ''
  service_category: ''
  slug: revefi-finops
  template: true
image: https://www.revefi.com/favicon.ico
layout: provider
mcp_servers:
- description: Revefi exposes a hosted Model Context Protocol (MCP) HTTP endpoint that lets MCP-compatible clients (Claude Code, Cursor, Claude Desktop, etc.) call Revefi tools to query metadata and operate on wareh
  name: Revefi MCP Server
  slug: revefi
modified: '2026-07-20'
name: Revefi
nav: Providers
network: true
overview: 'Revefi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Create a Custom Data Quality Monitor API, Delete an existing Custom Data Quality Monitor API, Get Custom Data Quality Monitors API, and 3 more. Tagged areas include Data, Data Quality, Data Observability, FinOps, and Cost Optimization.


  The Revefi catalog on APIs.io includes 1 Spectral governance ruleset.


  Revefi''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Revefi Plans Pricing
  plan_count: 7
  slug: revefi-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Revefi API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: revefi-rules
score:
  band: strong
  composite: 56.2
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
    base: 55.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.21
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 62.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 56.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/revefi/revefi-2026-08-17T081541.png
security:
- kind: authentication
  name: Revefi Authentication
  slug: revefi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Revefi Domain Security
  slug: revefi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Manage Revefi custom data quality monitors
  slug: revefi-manage-data-quality-monitors
  url: https://artifacts.apis.io/revefi/skills/revefi-manage-data-quality-monitors.md
slug: revefi
tags:
- Data
- Data Quality
- Data Observability
- FinOps
- Cost Optimization
- Analytics
- Snowflake
- Databricks
- BigQuery
- Artificial Intelligence
- MCP
website: https://revefi.com
---
