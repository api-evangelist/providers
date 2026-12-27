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
    mcp_registry_listing: listed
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/marketping-in/plans/marketping-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketping-in-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marketping-in/changelog/marketping-in-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/marketping-in-changelog.yml
- group: agent
  href: https://artifacts.apis.io/marketping-in/llms/marketping-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketping-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketping-in/mcp/marketping-in-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marketping-in-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marketping-in/well-known/marketping-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketping-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketping-in/hosts/marketping-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketping-in-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketping.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketping.in/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://marketping.in/press
- group: start
  title: ''
  type: Login
  url: https://marketping.in/auth/login
- group: auth
  href: https://artifacts.apis.io/marketping-in/security/marketping-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketping-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketping.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://marketping.in/pricing
- group: operate
  title: ''
  type: Support
  url: https://marketping.in/support
- group: other
  title: ''
  type: Features
  url: https://marketping.in/features
coverage:
  checked: '2026-11-18'
  detail: Provider docs are rendered client‑side JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://marketping.in/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: MarketPing is an AI‑powered Indian market intelligence platform that provides verified stock research and real‑time NSE/BSE alerts. It reads filings, classifies, scores importance and delivers concise summaries via WhatsApp, email or web, offering free access to company pages, screener, charts and AI‑driven insights for investors.
image: https://marketping.in/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.marketping.in.
  name: MarketPing MCP Server
  slug: marketping-in-mcp-yml
modified: '2026-11-17'
name: MarketPing
nav: Providers
network: true
overview: 'MarketPing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Market Intelligence, Stock-Alerts, NSE, and BSE.


  MarketPing''s developer surface includes changelog, pricing, support, and 12 more developer resources.'
plans:
- name: MarketPing Plans Pricing
  plan_count: 3
  slug: marketping-in-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marketping-in/marketping-in-2026-12-08T230218.png
security:
- kind: domain-security
  name: MarketPing Domain Security
  slug: marketping-in-domain-security
  summary_line: TLSv1.3 · DMARC
slug: marketping-in
tags:
- Artificial Intelligence
- Market Intelligence
- Stock-Alerts
- NSE
- BSE
website: https://marketping.in/
---
