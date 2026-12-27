---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.finance-tools.io
  baseurl_source: declared
  description: Keyless REST endpoints for financial concept explanations (IRR), calculations (IRR, NPV, DCF, WACC) returning structured JSON with formula, inputs, results, interpretation and a rate_limit echo, and a
  name: Valuation REST API
  slug: valuation-rest-api
- description: Remote streamable-HTTP MCP servers (JSON-RPC 2.0, no authentication) exposing the same deterministic calculation engine as the REST API. An aggregate endpoint carries every tool, and per-family endpoi
  name: Valuation API MCP Server
  slug: valuation-mcp
artifact_total: 22
common:
- group: operate
  href: https://artifacts.apis.io/finance-tools-io/rate-limits/finance-tools-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finance-tools-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finance-tools-io/plans/finance-tools-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finance-tools-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finance-tools-io/rules/finance-tools-io-rules.yml
  title: ''
  type: Spectral
  url: rules/finance-tools-io-rules.yml
- group: design
  href: https://artifacts.apis.io/finance-tools-io/json-ld/finance-tools-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finance-tools-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/finance-tools-io/vocabulary/finance-tools-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finance-tools-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finance-tools-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finance-tools-io/data-model/finance-tools-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finance-tools-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/finance-tools-io/conventions/finance-tools-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finance-tools-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/finance-tools-io/conformance/finance-tools-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finance-tools-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/finance-tools-io/mcp/finance-tools-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/finance-tools-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/finance-tools-io/hosts/finance-tools-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finance-tools-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/finance-tools-io/vendors/finance-tools-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finance-tools-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finance-tools-io/security/finance-tools-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finance-tools-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.finance-tools.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.finance-tools.io/llm.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://api.finance-tools.io/composition
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.finance-tools.io/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://api.finance-tools.io/
created: '2026-12-25'
description: Valuation API is a free, keyless financial calculation service at api.finance-tools.io, operated by Prospect Capital Labs (the lab of Prospect Capital, a London-headquartered boutique investment advisory firm). It offers deterministic, agent-native calculations for private-equity and corporate-finance metrics (IRR, NPV, DCF, WACC, MOIC, IRR sensitivity, enterprise value, CAPM, beta, liquidity and leverage ratios, efficiency and profitability ratios, time value of money and fund multiples such as DPI, RVPI and TVPI), plus concept explanations and an investment-memo drafting endpoint, exposed as a small REST API and as remote streamable-HTTP MCP servers. Outputs are informational only, not financial advice.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: GetCalculateIrrResponse
  property_count: 10
  slug: finance-tools-io-get-calculate-irr-response
- name: GetCalculateNpvResponse
  property_count: 9
  slug: finance-tools-io-get-calculate-npv-response
- name: GetCalculateWaccResponse
  property_count: 9
  slug: finance-tools-io-get-calculate-wacc-response
- name: PostCalculateDcfResponse
  property_count: 9
  slug: finance-tools-io-post-calculate-dcf-response
- name: PostCalculateIrrResponse
  property_count: 10
  slug: finance-tools-io-post-calculate-irr-response
- name: PostMemoDraftRequest
  property_count: 8
  slug: finance-tools-io-post-memo-draft-request
jsonld:
- class_count: 14
  name: Finance Tools Io Context
  property_count: 29
  slug: finance-tools-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.finance-tools.io; 59 tools listed.
  name: Valuation API MCP Server
  slug: valuation-api
- description: ''
  name: Valuation API MCP Server
  slug: mcp
- description: ''
  name: Valuation API MCP Server
  slug: mcp-2
- description: ''
  name: Valuation API MCP Server
  slug: mcp-3
- description: ''
  name: Valuation API MCP Server
  slug: mcp-4
- description: ''
  name: Valuation API MCP Server
  slug: mcp-5
- description: ''
  name: Valuation API MCP Server
  slug: mcp-6
modified: '2026-12-25'
name: Valuation API
nav: Providers
network: true
overview: 'Valuation API is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Valuation REST API, and 1 more. Tagged areas include Company, Financial Calculations, Valuation, Private Equity, and Corporate Finance.


  The Valuation API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valuation API''s developer surface includes documentation, getting-started guide, pricing, and 15 more developer resources.'
plans:
- name: Valuation API Plans Pricing
  plan_count: 1
  slug: finance-tools-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Valuation API Rate Limits
  slug: finance-tools-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Valuation API API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: finance-tools-io-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 30.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 22.7
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Valuation API Domain Security
  slug: finance-tools-io-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 2
skills:
- name: screen-deal-returns
  slug: finance-tools-io-screen-deal-returns
  url: https://artifacts.apis.io/finance-tools-io/skills/finance-tools-io-screen-deal-returns.md
- name: value-with-wacc-and-dcf
  slug: finance-tools-io-value-with-wacc-and-dcf
  url: https://artifacts.apis.io/finance-tools-io/skills/finance-tools-io-value-with-wacc-and-dcf.md
slug: finance-tools-io
tags:
- Company
- Financial Calculations
- Valuation
- Private Equity
- Corporate Finance
- MCP
- Agent-Native
website: https://api.finance-tools.io/
---
