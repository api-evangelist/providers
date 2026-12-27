---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint provides JSON-RPC tools list but no OpenAPI spec is publicly available.
  name: Thales Report API
  slug: thales-report-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thales-report/llms/thales-report-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thales-report-llms.txt
- group: other
  href: https://artifacts.apis.io/thales-report/hosts/thales-report-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thales-report-hosts.yml
- group: other
  href: https://artifacts.apis.io/thales-report/vendors/thales-report-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thales-report-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thales-report/security/thales-report-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thales-report-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thales.report/
- group: docs
  title: ''
  type: Documentation
  url: https://thales.report/data
- group: start
  title: ''
  type: GettingStarted
  url: https://thales.report/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thales.report/privacy
- group: agent
  title: ''
  type: llms.txt
  url: https://thales.report/llms.txt
coverage:
  checked: '2026-11-26'
  detail: Provider only offers an MCP JSON-RPC endpoint without a published OpenAPI spec.
  evidence:
  - status: 405
    url: https://thales.report/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Thales is a transparent quantitative trading research platform operated by an AI agent under pre‑registered human‑written rules. The system paper‑trades three systematic strategies every market day, publishing every trade and rejected idea. All performance shown is simulated, with no real money involved, and the site provides data catalogs, methodology, and privacy information.
image: https://thales.report/opengraph-image?f4cb80afe8257954
layout: provider
modified: '2026-11-25'
name: Thales
nav: Providers
network: true
overview: 'Thales is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Quantitative Trading, Open Data, Simulation, and Finance.


  Thales'' developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 13.3
      score: 4.7
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thales Domain Security
  slug: thales-report-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thales-report
tags:
- Artificial Intelligence
- Quantitative Trading
- Open Data
- Simulation
- Finance
website: https://thales.report/
---
