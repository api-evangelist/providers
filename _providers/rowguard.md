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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://rowguard-api.rowguard-api.workers.dev
  baseurl_source: spec
  description: The CSV validation API from RowGuard API Catalog — 1 operation(s) for csv validation.
  name: RowGuard API Catalog CSV validation API
  phrasing_intents:
  - id: validateCsv
    intent: Validate a CSV file before importing
    question: How do I catch bad rows in a CSV before it hits my database?
  phrasing_ops: 1
  slug: rowguard-csv-validation-api
- baseURL: https://rowguard-api.rowguard-api.workers.dev
  baseurl_source: spec
  conformant_ops: 1
  description: The Example API from RowGuard API Catalog — 1 operation(s) for example.
  name: RowGuard API Catalog Example API
  phrasing_intents:
  - id: getExample
    intent: Get a synthetic example request body
    question: Can I see a sample request body for the CSV validation endpoint?
  phrasing_ops: 1
  slug: rowguard-example-api
- baseURL: https://rowguard-api.rowguard-api.workers.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Healthz API from RowGuard API Catalog — 1 operation(s) for healthz.
  name: RowGuard API Catalog Healthz API
  phrasing_intents:
  - id: health
    intent: Check the CSV validation service is ready
    question: Is the CSV validation service up and ready?
  phrasing_ops: 1
  slug: rowguard-healthz-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/rowguard/plans/rowguard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rowguard-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rowguard/capabilities/rowguard-capability-edges.yml
  title: RowGuard API Catalog Business Capability Map
  type: CapabilityMap
  url: capabilities/rowguard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rowguard/overlays/rowguard-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rowguard-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rowguard/mcp/rowguard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rowguard-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rowguard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/rowguard/security/rowguard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rowguard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rowguard/security/rowguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowguard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rowguard/authentication/rowguard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rowguard-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://rowguard-api.rowguard-api.workers.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/58184962/2sBYAytUGg
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/dark-shadow-744867/rowguard-csv-validation-api/overview
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Frere527/rowguard-api-examples
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidapi.com/Frere527/api/rowguard-csv-validation1
- group: operate
  title: ''
  type: RateLimits
  url: https://rapidapi.com/Frere527/api/rowguard-csv-validation1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rapidapi.com/terms
- group: auth
  title: ''
  type: Security
  url: https://rowguard-api.rowguard-api.workers.dev/security
- group: start
  title: ''
  type: APIOnboarding
  url: https://rowguard-api.rowguard-api.workers.dev/.well-known/api-onboarding
- group: other
  title: ''
  type: APICatalog
  url: https://rowguard-api.rowguard-api.workers.dev/.well-known/api-catalog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://rowguard-api.rowguard-api.workers.dev/llms.txt
- group: agent
  href: https://artifacts.apis.io/rowguard/well-known/rowguard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rowguard-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rowguard/well-known/rowguard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rowguard-security.txt
created: '2026-09-12'
description: RowGuard validates UTF-8 CSV data against a caller-supplied column schema before it is imported into a database or automation workflow. In one HTTP request it reports missing values, type and format errors, out-of-range numbers, disallowed values, duplicate identifiers, and spreadsheet-formula (CSV injection) risks, returning record- and column-level references and optionally the rows that passed. It stores no files and calls no AI model, and is distributed through the RapidAPI marketplace.
finops:
- has_sources: true
  method: derived
  name: RowGuard API Catalog Finops
  primary_unit: subscription
  service_category: ''
  slug: rowguard-finops
  template: false
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: RowGuard API Catalog MCP Server
  slug: rowguard-mcp-yml
modified: '2026-09-13'
name: RowGuard API Catalog
nav: Providers
network: true
overview: 'RowGuard API Catalog publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: CSV validation API, Example API, and Healthz API. Tagged areas include CSV, Validation, Data Quality, Import, and Automation.


  The RowGuard API Catalog catalog on APIs.io includes 1 Spectral governance ruleset.


  RowGuard API Catalog''s developer surface includes authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: RowGuard API Catalog Plans Pricing
  plan_count: 4
  slug: rowguard-plans-pricing
- name: RowGuard API Catalog Price Estimates
  plan_count: 0
  slug: rowguard-price-estimates
random_paper: 35
rate_limits:
- limit_count: 9
  name: RowGuard API Catalog Rate Limits
  slug: rowguard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: RowGuard API Catalog API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: rowguard-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 48.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.22
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.5
    catalog_earned_first_party: 24.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 50.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rowguard/rowguard-2026-10-11T125426.png
security:
- kind: authentication
  name: RowGuard API Catalog Authentication
  slug: rowguard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RowGuard API Catalog Domain Security
  slug: rowguard-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: RowGuard API Catalog Vulnerability Disclosure
  slug: rowguard-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: rowguard-validate-csv
  slug: rowguard-validate-csv
  url: https://artifacts.apis.io/rowguard/skills/rowguard-validate-csv.md
slug: rowguard
tags:
- CSV
- Validation
- Data Quality
- Import
- Automation
website: https://rowguard-api.rowguard-api.workers.dev/
---
