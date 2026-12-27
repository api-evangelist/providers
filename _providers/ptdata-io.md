---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PtData Agentic Access
  operation_count: 4
  slug: ptdata-io-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://api.ptdata.io
  baseurl_source: declared
  description: Point-in-time corporate data (free + Pro)
  name: PtData Data API
  slug: ptdata-io-data-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/ptdata-io/agentic-access/ptdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ptdata-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ptdata-io/rate-limits/ptdata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ptdata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ptdata-io/plans/ptdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ptdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/rules/ptdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ptdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/json-ld/ptdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ptdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ptdata-io/vocabulary/ptdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ptdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ptdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/data-model/ptdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ptdata-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/conventions/ptdata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ptdata-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ptdata-io/authentication/ptdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ptdata-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/lifecycle/ptdata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ptdata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/errors/ptdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ptdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ptdata-io/conformance/ptdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ptdata-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ptdata-io/overlays/ptdata-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ptdata-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/ptdata-io/mcp/ptdata-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ptdata-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ptdata-io/mcp/ptdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ptdata-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ptdata-io/hosts/ptdata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ptdata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ptdata-io/packages/ptdata-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ptdata-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ptdata-io/packages/ptdata-io-packages.yml
  title: ''
  type: Packages
  url: packages/ptdata-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ptdata-io/security/ptdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ptdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ptdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.ptdata.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.ptdata.io/openapi/swagger
- group: commercial
  title: ''
  type: Pricing
  url: https://ptdata.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://api.ptdata.io/account/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ptdata-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.ptdata.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.ptdata.io/legal/privacy
created: '2026-12-25'
description: 'PtData (PtData S.A., Panama) provides true point-in-time US corporate financial data for accurate backtesting: fundamentals, SEC filings and survivorship-free index membership exactly as publicly known on any past date, with no restatements, survivorship bias or lookahead. Data is updated daily from SEC EDGAR and served over a REST API and an MCP server at api.ptdata.io for quants, analysts and AI agents. A free no-key tier is open for evaluation, with paid Pro and Scale plans adding commercial use, API keys and higher rate limits. A public correctness suite and open methodology are published on GitHub.'
image: https://ptdata.io/icon-512.png
json_schemas:
- name: EarningsEventResponse
  property_count: 11
  slug: ptdata-io-earnings-event-response
- name: FilingMetadataResponse
  property_count: 4
  slug: ptdata-io-filing-metadata-response
- name: FundamentalsResponse
  property_count: 5
  slug: ptdata-io-fundamentals-response
- name: IndexConstituentsResponse
  property_count: 5
  slug: ptdata-io-index-constituents-response
jsonld:
- class_count: 16
  name: Ptdata Io Context
  property_count: 56
  slug: ptdata-io-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server from PtData exposing point-in-time US corporate data (fundamentals, index constituents, SEC filing metadata, earnings events) over Streamable HTTP. The docs state the tools '
  name: PtData MCP Server
  slug: ptdata-mcp-server
modified: '2026-12-25'
name: PtData
nav: Providers
network: true
overview: 'PtData publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Data API. Tagged areas include Company, Financial Data, Point-In-Time Data, Fundamentals, and SEC EDGAR.


  The PtData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PtData''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 23 more developer resources.'
plans:
- name: PtData Plans Pricing
  plan_count: 3
  slug: ptdata-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 6
  name: PtData Rate Limits
  slug: ptdata-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PtData API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: ptdata-io-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 50.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.19
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 36.6
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: PtData Authentication
  slug: ptdata-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PtData Domain Security
  slug: ptdata-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: ptdata-earnings-event
  slug: ptdata-io-earnings-event
  url: https://artifacts.apis.io/ptdata-io/skills/ptdata-io-earnings-event.md
- name: ptdata-point-in-time-fundamentals
  slug: ptdata-io-point-in-time-fundamentals
  url: https://artifacts.apis.io/ptdata-io/skills/ptdata-io-point-in-time-fundamentals.md
- name: ptdata-survivorship-free-universe
  slug: ptdata-io-survivorship-free-universe
  url: https://artifacts.apis.io/ptdata-io/skills/ptdata-io-survivorship-free-universe.md
slug: ptdata-io
tags:
- Company
- Financial Data
- Point-In-Time Data
- Fundamentals
- SEC EDGAR
- Backtesting
- Quantitative Finance
- MCP
website: https://ptdata.io/
---
