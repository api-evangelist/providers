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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.rasgoml.com
  baseurl_source: declared
  description: Table metadata operations
  name: Rasgo Metadata API
  slug: rasgo-metadata-api
artifact_total: 6
collections:
- collection_type: open
  name: Rasgo Metadata API
  slug: open-rasgo-metadata-api
common:
- group: auth
  href: https://artifacts.apis.io/rasgo/security/rasgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rasgoml.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rasgoml.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rasgoml.com/rasgo-docs/readme.md
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rasgoml.com/rasgo-docs/api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rasgoml.com/rasgo-docs/set-up-rasgo.md
- group: start
  title: ''
  type: SignUp
  url: https://app.rasgoml.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.rasgoml.com/rasgo-docs/whats-new.md
- group: agent
  href: https://artifacts.apis.io/rasgo/llms/rasgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rasgo-llms.txt
- group: build
  href: https://artifacts.apis.io/rasgo/packages/rasgo-packages.yml
  title: ''
  type: Packages
  url: packages/rasgo-packages.yml
- group: build
  href: https://artifacts.apis.io/rasgo/packages/rasgo-packages.yml
  title: ''
  type: SDKs
  url: packages/rasgo-packages.yml
- group: auth
  href: https://artifacts.apis.io/rasgo/authentication/rasgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rasgo-authentication.yml
- group: design
  href: https://artifacts.apis.io/rasgo/conventions/rasgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rasgo-conventions.yml
- group: design
  href: https://artifacts.apis.io/rasgo/conformance/rasgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rasgo-conformance.yml
- group: design
  href: https://artifacts.apis.io/rasgo/lifecycle/rasgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rasgo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rasgo/changelog/rasgo-changelog.yml
  title: Rasgo changelog artifact
  type: ChangeLog
  url: changelog/rasgo-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rasgo/mcp/rasgo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rasgo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rasgo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Rasgo is an AI-powered Copilot for your data warehouse, letting teams query and analyze their data through natural-language interfaces while the data stays inside their existing warehouse. The Rasgo AI agent translates data-warehouse metadata into an LLM-friendly form and can be trained on a specific business domain through natural-language notes. It supports Snowflake and BigQuery (with Redshift and Delta Lake via Databricks on the roadmap) and integrates with OpenAI, Anthropic, Gemini, and dbt Cloud. Rasgo also offers a beta HTTP API (Enterprise plans and above) and an official Python SDK, pyrasgo, that grew out of its earlier data feature-engineering product line. Rasgo is backed by Insight Partners.
image: https://assets.website-files.com/6276a6c8de0316128b0a3844/6276a6c8de03160de50a38c5_rasgo-logo-inverted-rgb.svg
layout: provider
modified: '2026-07-20'
name: Rasgo
nav: Providers
network: true
overview: 'Rasgo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Metadata API. Tagged areas include Company, Data Warehouse, Analytics, Artificial Intelligence, and Natural-Language.


  The Rasgo catalog on APIs.io includes 1 Spectral governance ruleset.


  Rasgo''s developer surface includes documentation, API reference, getting-started guide, signup flow, changelog, authentication, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Rasgo API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: rasgo-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rasgo/rasgo-2026-09-02T152909.png
security:
- kind: authentication
  name: Rasgo Authentication
  slug: rasgo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rasgo Domain Security
  slug: rasgo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: Attach metadata notes to a Rasgo table
  slug: rasgo-attach-table-metadata
  url: https://artifacts.apis.io/rasgo/skills/rasgo-attach-table-metadata.md
slug: rasgo
tags:
- Company
- Data Warehouse
- Analytics
- Artificial Intelligence
- Natural-Language
- Snowflake
- BigQuery
- Business Intelligence
- Metadata
- SQL
website: https://www.rasgoml.com/
---
