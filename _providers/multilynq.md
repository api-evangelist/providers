---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MultiLynq's single normalized API for electronic fixed income trading across every major and emerging U.S. venue. It abstracts each venue's native messaging and trading protocol — RFQ negotiation, por
  name: MultiLynq Fixed Income Trading API
  slug: multilynq-fixed-income-trading-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/multilynq/security/multilynq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multilynq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.multilynq.com/
- group: operate
  title: ''
  type: Support
  url: https://www.multilynq.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/multilynq/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/MultiLynq
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/multilynq_stock/
- group: commercial
  href: https://artifacts.apis.io/multilynq/plans/multilynq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multilynq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/multilynq/rate-limits/multilynq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/multilynq-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/multilynq/llms/multilynq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multilynq-llms.txt
- group: build
  href: https://artifacts.apis.io/multilynq/packages/multilynq-packages.yml
  title: ''
  type: Packages
  url: packages/multilynq-packages.yml
- group: design
  href: https://artifacts.apis.io/multilynq/conformance/multilynq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/multilynq-conformance.yml
coverage:
  checked: '2026-08-26'
  detail: MultiLynq's API is its entire product, but the company publishes only a four-page WordPress brochure site whose single call to action is a contact form stating "a member of our team will be in touch shortly" — there is no docs, api or developer subdomain in DNS at all, so the specification exists solely inside a per-client onboarding engagement.
  evidence:
  - status: 200
    url: https://www.multilynq.com/contact/
  - status: 200
    url: https://www.multilynq.com/what-we-do/
  - status: 404
    url: https://www.multilynq.com/openapi.json
  - status: 404
    url: https://www.multilynq.com/docs
  - status: 404
    url: https://www.multilynq.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: 'MultiLynq is a fixed income trading technology company founded in 2018 by Patrick Scheideler and Scott Collins and based in Shrewsbury, New Jersey. It sells market integration as a service: a single high-performance API that normalizes the messaging and trading protocols of every major and emerging electronic U.S. fixed income trading venue — including MarketAxess, Tradeweb, Trumid, Bloomberg, ICE Bonds, LTX by Broadridge, Liquidnet, Octaura, TMC Bonds and Bonds.com — into one interface for credit, municipal bond and loan trading. The platform covers pre- and post-trade workflows including price dissemination, market data aggregation, RFQ negotiation, portfolio trading, auction mechanisms, quoting conventions, smart order routing, and post-trade reporting and reconciliation, delivered as a fully hosted solution in which clients establish a single physical connection to a MultiLynq data center while MultiLynq maintains all upstream venue connectivity. The company has raised
  funding from Citadel Securities and Jane Street. The API is the entire product, but it is sold and onboarded through a sales conversation: MultiLynq publishes no public developer portal, documentation, specification, SDK or pricing.'
image: https://www.multilynq.com/wp-content/uploads/2025/07/cropped-favicon-192x192.png
layout: provider
modified: '2026-08-26'
name: MultiLynq
nav: Providers
network: true
overview: 'MultiLynq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fixed Income, Bond Trading, Capital Markets, and Financial Services.


  MultiLynq''s developer surface includes support and 10 more developer resources.'
plans:
- name: MultiLynq Plans Pricing
  plan_count: 0
  slug: multilynq-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: MultiLynq Rate Limits
  slug: multilynq-rate-limits
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 20.6
      score: 10.7
      weight: 0.15
    base: 7.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/multilynq/multilynq-2026-09-02T150652.png
security:
- kind: domain-security
  name: MultiLynq Domain Security
  slug: multilynq-domain-security
  summary_line: TLSv1.3
slug: multilynq
tags:
- Company
- Fixed Income
- Bond Trading
- Capital Markets
- Financial Services
- Market Data
- Trading Connectivity
- Fintech
- API Integration
website: https://www.multilynq.com/
---
