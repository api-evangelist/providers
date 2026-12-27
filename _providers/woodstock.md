---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://woodstock.co/
- group: agent
  href: https://artifacts.apis.io/woodstock/mcp/woodstock-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/woodstock-mcp.yml
- group: agent
  href: https://artifacts.apis.io/woodstock/well-known/woodstock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woodstock-well-known.yml
- group: auth
  href: https://artifacts.apis.io/woodstock/authentication/woodstock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/woodstock-authentication.yml
- group: design
  href: https://artifacts.apis.io/woodstock/conformance/woodstock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/woodstock-conformance.yml
- group: agent
  href: https://artifacts.apis.io/woodstock/llms/woodstock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/woodstock-llms.txt
- group: auth
  href: https://artifacts.apis.io/woodstock/security/woodstock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woodstock-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://woodstock.co/ja/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://woodstock.co/ja/mcp/installation/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://woodstock.co/ja/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://woodstock.co/ja/fees
- group: operate
  title: ''
  type: Support
  url: https://woodstock.co/ja/faq
- group: company
  title: ''
  type: Blog
  url: https://zenn.dev/p/woodstock_tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/woodstock-tokyo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://woodstock.co/ja/legal/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://woodstock.co/ja/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/woodstock/terms/woodstock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/woodstock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/woodstock/privacy/woodstock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/woodstock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/woodstock/eligibility/woodstock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/woodstock-eligibility.yml
created: '2026-07-17'
description: Woodstock (Woodstock K.K., Tokyo) is a Japanese investment platform offering zero-commission, 24-hour US stock trading in JPY with fractional shares down to 0.0001-share increments. A Financial Products Intermediary registered with the Kanto Financial Bureau (No. 965), with customer assets held by affiliated broker AlpacaJapan, Woodstock's programmatic surface is a hosted Model Context Protocol server that lets AI agents like Claude, ChatGPT, and Grok manage portfolios, research US stocks, and place real trades after OAuth plus passkey authorization. Backed by Kindred Ventures, Coinbase, and Sony.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/woodstock.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.app.woodstock.co over HTTP.
  name: Woodstock MCP Server
  slug: woodstock
modified: '2026-07-21'
name: Woodstock
nav: Providers
network: true
overview: 'Woodstock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Stock Trading, Brokerage, and Fintech.


  Woodstock''s developer surface includes authentication, documentation, getting-started guide, signup flow, pricing, support, engineering blog, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 20.6
      score: 19.8
      weight: 0.15
    base: 25.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/woodstock/woodstock-2026-09-02T170920.png
security:
- kind: authentication
  name: Woodstock Authentication
  slug: woodstock-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Woodstock Domain Security
  slug: woodstock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: woodstock
tags:
- Company
- Investing
- Stock Trading
- Brokerage
- Fintech
- Japan
- MCP
- AI Agents
- Financial Services
website: https://woodstock.co/
---
