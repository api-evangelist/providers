---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Basis Charts providing crypto market data, charting, and analysis tools. Documentation is at the Docs site.
  name: Basis Charts API
  slug: basis-charts-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/basischarts-com/plans/basischarts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/basischarts-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/basischarts-com/authentication/basischarts-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/basischarts-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/basischarts-com/llms/basischarts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/basischarts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/basischarts-com/mcp/basischarts-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/basischarts-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/basischarts-com/hosts/basischarts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/basischarts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/basischarts-com/vendors/basischarts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/basischarts-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.basischarts.com/news
- group: start
  title: ''
  type: Login
  url: https://www.basischarts.com/login
- group: auth
  href: https://artifacts.apis.io/basischarts-com/security/basischarts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basischarts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.basischarts.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.basischarts.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.basischarts.com/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.basischarts.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.basischarts.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.basischarts.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.basischarts.com/contact
- group: commercial
  href: https://artifacts.apis.io/basischarts-com/terms/basischarts-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/basischarts-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/basischarts-com/privacy/basischarts-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basischarts-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/basischarts-com/eligibility/basischarts-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/basischarts-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/basischarts-com/ai-preferences/basischarts-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/basischarts-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/basischarts-com/data-license/basischarts-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/basischarts-com-data-license.yml
created: '2026-11-02'
description: Basis Charts provides a free, browser‑based crypto trading terminal that aggregates live market data, charting, order‑flow, derivatives, AI‑assisted analysis, and research tools. Users can build no‑code strategies, back‑test, and generate reports without needing an account, while the platform integrates data from exchanges like Binance, Bybit, OKX, and Hyperliquid. The service emphasizes transparency, traceability, and independent research, offering extensive documentation, tutorials, and a community of over 7,000 weekly visitors.
image: https://www.basischarts.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.basischarts.com.
  name: Basis Charts MCP Server
  slug: basischarts-com-mcp-yml
modified: '2026-11-02'
name: Basis Charts
nav: Providers
network: true
overview: 'Basis Charts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Trading, Charting, Artificial Intelligence, and Research.


  Basis Charts'' developer surface includes authentication, documentation, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: Basis Charts Plans Pricing
  plan_count: 1
  slug: basischarts-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 20.6
      score: 19.3
      weight: 0.15
    base: 25.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Basis Charts Authentication
  slug: basischarts-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Basis Charts Domain Security
  slug: basischarts-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basischarts-com
tags:
- Cryptocurrency
- Trading
- Charting
- Artificial Intelligence
- Research
- Free
website: https://www.basischarts.com/
---
