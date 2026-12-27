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
    auth_clarity: open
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Historical NSE cash-market OHLCV data for ~5,000 listed equities over the last 5 years, exposed as a Model Context Protocol (MCP) server for direct use by Claude, ChatGPT and other MCP-capable AI assi
  name: NSE Bhavcopy MCP Server
  slug: nse-bhavcopy-mcp-server
- description: Near-real-time NSE cash-market data (delayed 1-3 minutes, refreshed every 1-5 minutes) exposed as a Model Context Protocol (MCP) server for direct use by Claude, ChatGPT and other MCP-capable AI assis
  name: NSE Capital Market Live MCP Server
  slug: nse-capital-market-live-mcp-server
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/nse-india-com/authentication/nse-india-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nse-india-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/nse-india-com/plans/nse-india-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nse-india-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nse-india-com/conventions/nse-india-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nse-india-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nse-india-com/lifecycle/nse-india-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nse-india-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nse-india-com/conformance/nse-india-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nse-india-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/nse-india-com/hosts/nse-india-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nse-india-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nse-india-com/vendors/nse-india-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nse-india-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nse-india-com/security/nse-india-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nse-india-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nseindia.com
- group: operate
  title: ''
  type: Support
  url: https://www.nseindia.in/contact/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nseindia.in/resources/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.nseindia.in/resources/exchange-communication-press-releases
created: '2026-12-23'
description: The National Stock Exchange of India Limited (NSE) is India's leading securities exchange, headquartered in Mumbai. Incorporated in 1992 and launched in 1994 as the country's first demutualised electronic exchange, NSE provides trading, clearing and settlement services across equities, equity derivatives, currency derivatives, commodity derivatives, debt and interest-rate derivatives, mutual funds, exchange traded funds and electronic gold receipts, along with primary-market listings, market data products, investor education and market surveillance for the Indian capital markets.
examples:
- key_count: 3
  name: National Stock Exchange of India Cm Market Mcp Tools List
  slug: nse-india-com-cm-market-mcp-tools-list
- key_count: 3
  name: National Stock Exchange of India Nse Bhavcopy Mcp Tools List
  slug: nse-india-com-nse-bhavcopy-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: National Stock Exchange of India MCP Server
  slug: mcp
- description: ''
  name: National Stock Exchange of India MCP Server
  slug: mcp-2
modified: '2026-12-25'
name: National Stock Exchange of India
nav: Providers
network: true
overview: 'National Stock Exchange of India is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Exchange, Capital Markets, Securities, Trading, and Derivatives.


  National Stock Exchange of India''s developer surface includes authentication, support, engineering blog, and 9 more developer resources.'
plans:
- name: National Stock Exchange of India Plans Pricing
  plan_count: 1
  slug: nse-india-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: National Stock Exchange of India Rate Limits
  slug: nse-india-com-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.6
      score: 19.1
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.53
  coverage:
    artifact_dirs: 15
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 18.6
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: National Stock Exchange of India Authentication
  slug: nse-india-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: National Stock Exchange of India Domain Security
  slug: nse-india-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nse-india-com
tags:
- Stock Exchange
- Capital Markets
- Securities
- Trading
- Derivatives
- India
- Financial Services
website: https://www.nseindia.com
---
