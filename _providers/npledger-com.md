---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for NP Ledger platform providing nonprofit fund accounting operations.
  name: NP Ledger API
  slug: np-ledger-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/npledger-com/plans/npledger-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/npledger-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/npledger-com/llms/npledger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/npledger-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/npledger-com/mcp/npledger-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/npledger-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/npledger-com/well-known/npledger-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/npledger-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/npledger-com/hosts/npledger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/npledger-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://npledger.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://npledger.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://npledger.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://npledger.com/accounts/login/
- group: docs
  title: ''
  type: Documentation
  url: https://npledger.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://npledger.com/docs/getting-started/bank-accounts
- group: auth
  href: https://artifacts.apis.io/npledger-com/security/npledger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/npledger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://npledger.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation is available at https://npledger.com/docs/ but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://npledger.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NP Ledger provides nonprofit fund accounting software, enabling small nonprofits to manage their finances, prepare Form 990, and migrate from QuickBooks or Aplos without rebuilding books. The platform offers guided migration, comprehensive reporting, and compliance tools tailored for the nonprofit sector, helping organizations focus on their mission while maintaining accurate financial records.
image: https://npledger.com/static/img/og-image.06fda10a7516.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.npledger.com.
  name: NP Ledger MCP Server
  slug: npledger-com-mcp-yml
modified: '2026-11-19'
name: NP Ledger
nav: Providers
network: true
overview: 'NP Ledger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Accounting, Software, Fund Management, and NP Ledger.


  NP Ledger''s developer surface includes pricing, documentation, getting-started guide, and 10 more developer resources.'
plans:
- name: NP Ledger Plans Pricing
  plan_count: 6
  slug: npledger-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NP Ledger Domain Security
  slug: npledger-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: npledger-com
tags:
- Non-Profit
- Accounting
- Software
- Fund Management
- NP Ledger
website: https://npledger.com/
---
