---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    idempotency: documented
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
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) giving a personal AI assistant read access to the ATALANA crypto-futures terminal: market pulse and regime, screener tabs and changes, coin cards and volume profile'
  name: ATALANA MCP Server
  slug: atalana-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/atalana-io/rate-limits/atalana-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atalana-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atalana-io/plans/atalana-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atalana-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atalana-io/conventions/atalana-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/atalana-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/atalana-io/conventions/atalana-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atalana-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/atalana-io/authentication/atalana-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atalana-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/atalana-io/conformance/atalana-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atalana-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atalana-io/llms/atalana-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atalana-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/atalana-io/well-known/atalana-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atalana-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/atalana-io/hosts/atalana-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/atalana-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/atalana-io/integrations/atalana-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/atalana-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atalana-io/vendors/atalana-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/atalana-io-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://atalana.io/crypto-futures/guides/
- group: auth
  href: https://artifacts.apis.io/atalana-io/security/atalana-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atalana-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atalana.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://atalana.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.atalana.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.atalana.io
- group: operate
  title: ''
  type: Support
  url: https://atalana.io/help/
- group: operate
  title: ''
  type: FAQ
  url: https://atalana.io/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atalana.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atalana.io/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/atalana_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Atalana_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://atalana.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://atalana.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://atalana.io/privacy/
created: '2026-12-24'
description: 'ATALANA is a UK-operated web terminal for crypto-futures traders: a screener that sorts listed coins into tabs (In play now, Momentum, Range, Liquidation, Avoid), an order book ladder, footprint charts, liquidations, volume profile and price, liquidation and volume alerts delivered in the terminal, Telegram and e-mail. It is analytics only and places no orders. ATALANA runs a remote Model Context Protocol server at mcp.atalana.io that lets a personal AI assistant read market state, screener tabs, coin cards, liquidation history and event outcomes, and on Pro manage the user''s alerts, authenticated with a personal Bearer key and metered in daily units.'
image: https://atalana.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atalana.io over streamable HTTP requiring an API key; 32 tools listed.
  name: ATALANA MCP server
  slug: io-atalana-terminal
modified: '2026-12-24'
name: ATALANA
nav: Providers
network: true
overview: 'ATALANA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Futures, Market Data, and Trading Analytics.


  ATALANA''s developer surface includes authentication, documentation, pricing, signup flow, support, FAQ, YouTube channel, and 19 more developer resources.'
plans:
- name: ATALANA Plans Pricing
  plan_count: 3
  slug: atalana-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 6
  name: ATALANA Rate Limits
  slug: atalana-io-rate-limits
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.6
      score: 34.6
      weight: 0.15
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: UK
      standard: uk-gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ATALANA Authentication
  slug: atalana-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ATALANA Domain Security
  slug: atalana-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atalana-io
tags:
- Company
- Cryptocurrency
- Futures
- Market Data
- Trading Analytics
- MCP
- Alerts
website: https://atalana.io/
---
