---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The provider offers a free data‑driven analysis platform but does not publish a public API specification.
  name: RULE TRADE API
  slug: rule-trade-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.ruletrade.jp/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.ruletrade.jp/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/ruletrade-jp/plans/ruletrade-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruletrade-jp-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ruletrade-jp/llms/ruletrade-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruletrade-jp-llms.txt
- group: agent
  href: https://artifacts.apis.io/ruletrade-jp/mcp/ruletrade-jp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ruletrade-jp-mcp.yml
- group: other
  href: https://artifacts.apis.io/ruletrade-jp/hosts/ruletrade-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ruletrade-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruletrade-jp/vendors/ruletrade-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ruletrade-jp-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://app.ruletrade.jp/pricing
- group: start
  title: ''
  type: Login
  url: https://app.ruletrade.jp/login
- group: auth
  href: https://artifacts.apis.io/ruletrade-jp/security/ruletrade-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruletrade-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruletrade.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://ruletrade.jp/learn.html
- group: operate
  title: ''
  type: Contact
  url: mailto:oo12takemaru@gmail.com
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found despite probing documented hosts.
  evidence:
  - status: 405
    url: https://ruletrade.jp/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: RULE TRADE provides free, data‑driven analysis of Japanese stock trading rules. The site offers extensive back‑tested research on technical indicators, market folklore, and classic trading strategies, presenting results, methodology, and educational content without recommending specific securities. All content is freely accessible and aims to help investors apply rule‑based approaches to equity markets.
image: https://ruletrade.jp/images/ogp/index.png
layout: provider
mcp_servers:
- description: Remote MCP server at ruletrade.jp.
  name: RULE TRADE MCP Server
  slug: ruletrade-jp-mcp-yml
modified: '2026-11-24'
name: RULE TRADE
nav: Providers
network: true
overview: 'RULE TRADE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investing, Stock Market, Japan, and Education.


  RULE TRADE''s developer surface includes pricing, documentation, and 11 more developer resources.'
plans:
- name: RULE TRADE Plans Pricing
  plan_count: 1
  slug: ruletrade-jp-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 19.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RULE TRADE Domain Security
  slug: ruletrade-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruletrade-jp
tags:
- Finance
- Investing
- Stock Market
- Japan
- Education
website: https://ruletrade.jp/
---
