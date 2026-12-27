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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OAK Research Agentic Access
  operation_count: 4
  slug: oakresearch-io-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Minimal discovery document for the public OAK Research read‑only API surface.
  name: OAK Research Public API
  slug: oak-research-public-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/oakresearch-io/agentic-access/oakresearch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oakresearch-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oakresearch-io/rules/oakresearch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/oakresearch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/oakresearch-io/conformance/oakresearch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oakresearch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oakresearch-io/llms/oakresearch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oakresearch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/oakresearch-io/well-known/oakresearch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oakresearch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oakresearch-io/hosts/oakresearch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oakresearch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/oakresearch-io/vendors/oakresearch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oakresearch-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://oakresearch.io/en/feed/news
- group: other
  title: ''
  type: Leadership
  url: https://oakresearch.io/en/team
- group: auth
  href: https://artifacts.apis.io/oakresearch-io/security/oakresearch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oakresearch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oakresearch.io/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://oakresearch.io/.well-known/openapi.json
  - status: 401
    url: https://oakresearch.io/api/mcp
  - status: 200
    url: https://oakresearch.io/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: OAK Research provides independent research and data on cryptocurrency, stocks, ETFs, commodities, and forex. It offers in‑depth analyses, live market data, and expert insights through premium feeds, dashboards, and reports. The platform also includes tools such as the OAK Index, yields, portfolios, and AI‑driven trading benchmarks, catering to both retail and institutional investors seeking comprehensive market intelligence.
image: https://oakresearch.io/api/og?label=Home
layout: provider
modified: '2026-11-20'
name: OAK Research
nav: Providers
network: true
overview: 'OAK Research is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Finance, Research, and Data.


  The OAK Research catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: OAK Research API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: oakresearch-io-rules
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 87.5
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OAK Research Domain Security
  slug: oakresearch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oakresearch-io
tags:
- Company
- Cryptocurrency
- Finance
- Research
- Data
website: https://oakresearch.io/
---
