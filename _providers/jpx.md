---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-11-28'
api_count: 8
apis:
- description: Listed issue master, daily and morning-session OHLCV, minute bars and tick trades (add-on), earnings calendar, and weekly trading by investor type for Tokyo Stock Exchange equities, under /v2/equities
  name: J-Quants Equities API
  slug: j-quants-equities-api
- description: Market-structure datasets under /v2/markets/* - trading calendar, short sale position reports, short ratio by sector, weekly margin interest, daily margin alerts, and breakdown trading data.
  name: J-Quants Markets API
  slug: j-quants-markets-api
- description: Daily OHLC for TOPIX and other JPX indices under /v2/indices/* endpoints, with plan-gated access (TOPIX from Light, full index set from Standard).
  name: J-Quants Indices API
  slug: j-quants-indices-api
- description: Corporate financial data under /v2/fins/* - summary report figures (EPS, forecasts), detailed BS/PL/CF statements, and cash dividend data sourced from TDnet disclosures.
  name: J-Quants Financials API
  slug: j-quants-financials-api
- description: Daily OHLC for Osaka Exchange futures and options under /v2/derivatives/*, including Nikkei 225 options (Standard plan) and the full futures/options universe (Premium plan).
  name: J-Quants Derivatives API
  slug: j-quants-derivatives-api
- description: Structured data extracted from EDINET regulatory filings under /v2/edinet/* - major shareholders, cross-shareholdings (policy holdings), and large volume holding reports.
  name: J-Quants EDINET Data API
  slug: j-quants-edinet-api
- description: Add-on access to TDnet timely-disclosure documents - a disclosure index (/td/list), document file retrieval (/td/files), and bulk CSV download (/td/bulk) covering five years of filings.
  name: J-Quants TDnet Disclosure API
  slug: j-quants-tdnet-api
- description: File-based delivery alongside the REST endpoints - list available bulk files (/bulk/list) and download gzipped CSV extracts (/bulk/get) for supported datasets.
  name: J-Quants Bulk Download API
  slug: j-quants-bulk-download-api
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/jpx/security/jpx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jpx-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jpx/llms/jpx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jpx-llms.txt
- group: agent
  href: https://artifacts.apis.io/jpx/mcp/jpx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jpx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jpx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/jpx/packages/jpx-packages.yml
  title: ''
  type: Packages
  url: packages/jpx-packages.yml
- group: build
  href: https://artifacts.apis.io/jpx/packages/jpx-packages.yml
  title: ''
  type: SDKs
  url: packages/jpx-packages.yml
- group: build
  href: https://artifacts.apis.io/jpx/cli/jpx-cli.yml
  title: ''
  type: CLI
  url: cli/jpx-cli.yml
- group: auth
  href: https://artifacts.apis.io/jpx/authentication/jpx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jpx-authentication.yml
- group: design
  href: https://artifacts.apis.io/jpx/conventions/jpx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jpx-conventions.yml
- group: design
  href: https://artifacts.apis.io/jpx/errors/jpx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jpx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jpx/conformance/jpx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jpx-conformance.yml
- group: design
  href: https://artifacts.apis.io/jpx/lifecycle/jpx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jpx-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://jpx-jquants.com/en/help/incident
- group: operate
  title: ''
  type: Deprecation
  url: https://jpx-jquants.com/en/spec/migration-v1-v2
- group: operate
  href: https://artifacts.apis.io/jpx/changelog/jpx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jpx-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://jpx-jquants.com/en/spec/release
- group: operate
  href: https://artifacts.apis.io/jpx/rate-limits/jpx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jpx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jpx/plans/jpx-plans.yml
  title: ''
  type: Plans
  url: plans/jpx-plans.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://jpx-jquants.com/en/spec/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://jpx-jquants.com/en/spec
- group: company
  title: ''
  type: Website
  url: https://www.jpx.co.jp/english/
- group: start
  title: ''
  type: Portal
  url: https://jpx-jquants.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://jpx-jquants.com/en/spec
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/J-Quants
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/japan-exchange-group
- group: company
  title: ''
  type: Blog
  url: https://qiita.com/j_quants
- group: commercial
  title: ''
  type: Pricing
  url: https://jpx-jquants.com/en#pricing
- group: start
  title: ''
  type: SignUp
  url: https://jpx-jquants.com/en/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jpx.co.jp/english/term-of-use/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jpx.co.jp/english/corporate/governance/security/personal-information/index.html
- group: operate
  title: ''
  type: Support
  url: https://jpx-jquants.com/en/help
- group: commercial
  href: https://artifacts.apis.io/jpx/terms/jpx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jpx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jpx/privacy/jpx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jpx-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/jpx/deprecation/jpx-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/jpx-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/jpx/eligibility/jpx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jpx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jpx/ai-preferences/jpx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jpx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jpx/data-license/jpx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jpx-data-license.yml
created: '2026-07-21'
description: JPX (Japan Exchange Group) operates the Tokyo Stock Exchange, Osaka Exchange, and Tokyo Commodity Exchange, and sells Japanese market data through its JPX Market Innovation & Research arm. Its developer-facing product is the J-Quants API - a self-serve, subscription REST API (Free/Light/Standard/Premium plans, x-api-key auth, base https://api.jquants.com/v2) delivering historical equities OHLCV/minute/tick bars, indices, derivatives, financial statements, short-selling and margin data, EDINET filings, and TDnet disclosures, plus bulk CSV download, an MCP server, and a CLI - licensed to individual investors only. Institutional real-time data (FLEX Standard and FLEX MBO order-book feeds) and corporate historical data (J-Quants Pro via API/SFTP/Snowflake, J-Quants DataCube) are sales-gated services.
finops:
- has_sources: true
  method: derived
  name: JPX (Japan Exchange Group) Finops
  primary_unit: add-on
  service_category: ''
  slug: jpx-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jpx.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 7 tools listed.
  name: JPX (Japan Exchange Group) MCP Server
  slug: j-quants-doc-mcp
modified: '2026-07-22'
name: JPX (Japan Exchange Group)
nav: Providers
network: true
overview: 'JPX (Japan Exchange Group) is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Stocks, Exchange, and Trading.


  JPX (Japan Exchange Group)''s developer surface includes CLI, authentication, changelog, release notes, getting-started guide, API reference, developer portal, and 30 more developer resources.'
plans:
- name: JPX (Japan Exchange Group) Plans
  plan_count: 6
  slug: jpx-plans
random_paper: 0
rate_limits:
- limit_count: 8
  name: JPX (Japan Exchange Group) Rate Limits
  slug: jpx-rate-limits
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 20.6
      score: 23.1
      weight: 0.15
    base: 51.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.14
  coverage:
    artifact_dirs: 29
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 78.6
    discoverability: 76.7
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 52.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jpx/jpx-2026-07-22T202441.png
security:
- kind: authentication
  name: JPX (Japan Exchange Group) Authentication
  slug: jpx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: JPX (Japan Exchange Group) Domain Security
  slug: jpx-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: jquants-cli-usage
  slug: jpx-jquants-cli-usage
slug: jpx
tags:
- Finance
- Market Data
- Stocks
- Exchange
- Trading
- Derivatives
- Indices
- Reference Data
- Japan
website: https://www.jpx.co.jp/english/
---
