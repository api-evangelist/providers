---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mcpanalytics.ai
  baseurl_source: declared
  description: 'MCP Analytics API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MCP Analytics API
  slug: mcpanalytics-ai-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/mcpanalytics-ai/plans/mcpanalytics-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpanalytics-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpanalytics-ai/rules/mcpanalytics-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpanalytics-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpanalytics-ai/json-ld/mcpanalytics-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpanalytics-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpanalytics-ai/vocabulary/mcpanalytics-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpanalytics-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcpanalytics-ai/data-model/mcpanalytics-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpanalytics-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mcpanalytics-ai/authentication/mcpanalytics-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpanalytics-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpanalytics-ai/conformance/mcpanalytics-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpanalytics-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpanalytics-ai/llms/mcpanalytics-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpanalytics-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpanalytics-ai/a2a/mcpanalytics-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mcpanalytics-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mcpanalytics-ai/well-known/mcpanalytics-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpanalytics-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpanalytics-ai/hosts/mcpanalytics-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpanalytics-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpanalytics-ai/vendors/mcpanalytics-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpanalytics-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://mcpanalytics.ai/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcpanalytics.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://mcpanalytics.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/mcpanalytics-ai/security/mcpanalytics-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpanalytics-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpanalytics.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mcpanalytics.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpanalytics.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpanalytics.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpanalytics.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://mcpanalytics.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://mcpanalytics.ai/support
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://mcpanalytics.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MCP Analytics provides statistical analysis services that are reproducible and defensible. Users can upload data and receive detailed reports with R code, citations, and assumptions, enabling verification and repeatability. The platform offers a pipeline for building custom analyses, a library of example analyses, and tools for tracking and modifying reports. It emphasizes transparency, reproducibility, and the ability to re‑run analyses on new data, catering to businesses seeking reliable, auditable insights.
image: https://mcpanalytics.ai/assets/og-image.png
json_schemas:
- name: GetToolsStatusProcessingidResponse
  property_count: 1
  slug: mcpanalytics-ai-get-tools-status-processingid-response
- name: PostMcpApiKeyRequest
  property_count: 4
  slug: mcpanalytics-ai-post-mcp-api-key-request
- name: PostMcpDiscoverRequest
  property_count: 4
  slug: mcpanalytics-ai-post-mcp-discover-request
jsonld:
- class_count: 3
  name: Mcpanalytics Ai Context
  property_count: 5
  slug: mcpanalytics-ai-context
layout: provider
modified: '2026-11-18'
name: MCP Analytics
nav: Providers
network: true
overview: 'MCP Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Statistical Analysis, Data Science, Business Analytics, Reproducible Analytics, and Custom Analytics.


  The MCP Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCP Analytics'' developer surface includes authentication, signup flow, getting-started guide, documentation, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: MCP Analytics Plans Pricing
  plan_count: 2
  slug: mcpanalytics-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MCP Analytics API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: mcpanalytics-ai-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.21
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 37.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpanalytics-ai/mcpanalytics-ai-2026-12-08T230425.png
security:
- kind: authentication
  name: MCP Analytics Authentication
  slug: mcpanalytics-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MCP Analytics Domain Security
  slug: mcpanalytics-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcpanalytics-ai
tags:
- Statistical Analysis
- Data Science
- Business Analytics
- Reproducible Analytics
- Custom Analytics
- Data Connectors
- AI Agent Integration
website: https://mcpanalytics.ai/
---
