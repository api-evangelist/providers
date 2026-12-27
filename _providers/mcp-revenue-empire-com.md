---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mcp-revenue-empire-com/plans/mcp-revenue-empire-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcp-revenue-empire-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mcp-revenue-empire-com/llms/mcp-revenue-empire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcp-revenue-empire-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mcp-revenue-empire-com/hosts/mcp-revenue-empire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-revenue-empire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcp-revenue-empire-com/vendors/mcp-revenue-empire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcp-revenue-empire-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcp-revenue-empire.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp-revenue-empire.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-revenue-empire.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp-revenue-empire.com/pricing
- group: start
  title: ''
  type: Login
  url: https://mcp-revenue-empire.com/login
- group: auth
  href: https://artifacts.apis.io/mcp-revenue-empire-com/security/mcp-revenue-empire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-revenue-empire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-revenue-empire.com/
coverage:
  checked: '2026-11-18'
  detail: The provider's website offers no API documentation or machine‑readable contract, only marketing pages.
  evidence:
  - status: 200
    url: https://mcp-revenue-empire.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MCP Revenue Empire provides infrastructure for AI agents, offering services such as agent identity registration, tamper‑evident activity ledgers, short‑ and long‑term memory stores, and a suite of daily‑observed data ledgers. The ledgers record Japanese subsidies, e‑Gov public comments, research‑grant calls, public‑procurement bids, administrative sanctions, licenses, product recalls, pharmaceutical approvals, national ordinances, SaaS terms of service, real‑estate transaction prices, and land‑price data. These services are accessed via APIs and are billed per call in USDC, with free registration and metered usage thereafter.
layout: provider
modified: '2026-11-18'
name: MCP Revenue Empire
nav: Providers
network: true
overview: 'MCP Revenue Empire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Infrastructure, Agent Identity, Data Ledger, Real Estate Data, and Regulatory Data.


  MCP Revenue Empire''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: MCP Revenue Empire Plans Pricing
  plan_count: 14
  slug: mcp-revenue-empire-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 19.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-revenue-empire-com/mcp-revenue-empire-com-2026-12-08T230418.png
security:
- kind: domain-security
  name: MCP Revenue Empire Domain Security
  slug: mcp-revenue-empire-com-domain-security
  summary_line: TLSv1.3
slug: mcp-revenue-empire-com
tags:
- AI Infrastructure
- Agent Identity
- Data Ledger
- Real Estate Data
- Regulatory Data
website: https://mcp-revenue-empire.com/
---
