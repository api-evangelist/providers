---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote Model Context Protocol server (Streamable HTTP, no sign-in) that lets AI assistants search Pricefolio's checked catalogue of products sold by Dutch and Belgian shops. Its read-only tools
  name: Pricefolio MCP Server
  slug: pricefolio-mcp-server
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/pricefol-io/rate-limits/pricefol-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pricefol-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pricefol-io/plans/pricefol-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pricefol-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pricefol-io/conventions/pricefol-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pricefol-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/pricefol-io/llms/pricefol-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricefol-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pricefol-io/hosts/pricefol-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pricefol-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pricefol-io/integrations/pricefol-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pricefol-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pricefol-io/vendors/pricefol-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pricefol-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pricefol-io/security/pricefol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricefol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pricefol.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pricefol.io/assistants
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pricefol.io/assistenten
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pricefol.io/prijzen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pricefol.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pricefol.io/privacy
created: '2026-12-25'
description: Pricefolio is a Dutch personal shopping assistant and price tracker, run from The Hague, that follows product prices at shops in the Netherlands and Belgium (and foreign shops delivering there), showing today's lowest price, the cheapest shop, stock and a 30-day price history, with free email price alerts on the web and in iOS and Android apps. It answers AI assistants through a public, no-sign-in remote Model Context Protocol server with read-only product search, product detail and where-to-buy tools, listed in the Claude connector directory, the ChatGPT plugin directory and the official MCP Registry. It states it offers no catalogue export and no public pricing API.
image: https://www.pricefol.io/og-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.pricefol.io; 3 tools listed.
  name: Pricefolio MCP Server
  slug: io-pricefol-pricefolio
modified: '2026-12-25'
name: Pricefolio
nav: Providers
network: true
overview: 'Pricefolio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Comparison, Price Tracking, Shopping, and E-Commerce.


  Pricefolio''s developer surface includes documentation, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: Pricefolio Plans Pricing
  plan_count: 4
  slug: pricefol-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Pricefolio Rate Limits
  slug: pricefol-io-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pricefolio Domain Security
  slug: pricefol-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pricefol-io
tags:
- Company
- Price Comparison
- Price Tracking
- Shopping
- E-Commerce
- MCP
- Netherlands
- Belgium
- Consumer
website: https://www.pricefol.io/
---
