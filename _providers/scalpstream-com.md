---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Machine-payable US recall lookups over x402. Given a product, brand, ingredient or vehicle (make/model/year), returns active recalls across FDA food/drug/device enforcement, NHTSA vehicle safety campa
  name: RecallScout
  slug: recallscout
- description: 'Machine-payable air-quality queries over x402 with global coverage: current US AQI and pollutant breakdown for a lat/lon, an EPA (AirNow) based verdict on whether it is safe to exercise outdoors, and '
  name: AirScout
  slug: airscout
- description: 'Machine-payable US border-crossing queries over x402. Ranks all 85 US ports of entry by all-in time - the drive there plus the live CBP wait once there - per lane type (standard, SENTRI/NEXUS, Ready, '
  name: BorderScout
  slug: borderscout
- description: 'Machine-payable cheapest-fuel queries over x402. Station-level prices for Spain, France and Italy and official regional averages for the US, by location and grade, with an optional smart ranking that '
  name: FuelScout
  slug: fuelscout
- description: 'Machine-payable, impersonal research feeds over x402: ranked 0-30 DTE options candidates (/picks), dividend and tax-free municipal income (/dividends), crypto scalp candidates (/crypto) and risk-adjus'
  name: ScalpStream Research
  slug: scalpstream-research
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://www.scalpstream.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.scalpstream.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/scalpstream-com/security/scalpstream-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalpstream-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scalpstream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recallscout.scalpstream.com/.well-known/x402
- group: start
  title: ''
  type: GettingStarted
  url: https://www.scalpstream.com/#Products
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scalpstream.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DV1-321
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/DV1-321/scalpstream-mcp
- group: other
  href: https://artifacts.apis.io/scalpstream-com/a2a/scalpstream-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scalpstream-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scalpstream-com/mcp/scalpstream-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scalpstream-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/scalpstream-com/packages/scalpstream-com-packages.yml
  title: ''
  type: Packages
  url: packages/scalpstream-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/scalpstream-com/well-known/scalpstream-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalpstream-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalpstream-com/x402/scalpstream-com-x402.yml
  title: ''
  type: X-X402
  url: x402/scalpstream-com-x402.yml
- group: agent
  href: https://artifacts.apis.io/scalpstream-com/llms/scalpstream-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalpstream-com-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://recallscout.scalpstream.com/llms.txt
- group: design
  href: https://artifacts.apis.io/scalpstream-com/conformance/scalpstream-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalpstream-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/scalpstream-com/conventions/scalpstream-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scalpstream-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scalpstream-com/authentication/scalpstream-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalpstream-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalpstream-com/errors/scalpstream-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scalpstream-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scalpstream-com/lifecycle/scalpstream-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scalpstream-com-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/scalpstream-com/plans/scalpstream-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scalpstream-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scalpstream-com/rate-limits/scalpstream-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scalpstream-com-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/scalpstream-com/changelog/scalpstream-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scalpstream-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scalpstream-com/data-model/scalpstream-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scalpstream-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/scalpstream-com/sandbox/scalpstream-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/scalpstream-com-sandbox.yml
- group: other
  href: https://artifacts.apis.io/scalpstream-com/regulatory/scalpstream-com-regulatory-posture.yml
  title: ''
  type: X-RegulatoryPosture
  url: regulatory/scalpstream-com-regulatory-posture.yml
created: '2026-09-19'
description: 'ScalpStream operates a family of machine-payable data APIs built for autonomous agents: RecallScout (active US FDA, NHTSA and CPSC recalls with severity normalised across the three regulators), AirScout (global air quality with an EPA-based outdoor-exertion verdict and the cleanest window ahead), BorderScout (all 85 US ports of entry ranked by drive-plus-wait time per lane), FuelScout (cheapest fuel - station-level for Spain, France and Italy, official regional averages for the US) and ScalpStream Research (impersonal ranked options, dividend, crypto and yield feeds). Every service is a plain HTTPS GET priced at a flat $0.01 per request and settled per request over x402 (HTTP 402) in USDC on Base, Arbitrum or Polygon or XRP/RLUSD on the XRP Ledger - no accounts, no API keys, no subscriptions - with a free preview on every host, an A2A agent card and JSON-RPC endpoint per service, and a first-party local MCP server (scalpmcp) that buys from all of them with the user''s own wallet.'
image: https://recallscout.scalpstream.com/icon.png
json_schemas:
- name: Scalpstream Com Research
  property_count: 0
  slug: scalpstream-com-research
layout: provider
mcp_servers:
- description: 'Two MCP surfaces exist and they are different things. (1) FIRST-PARTY, LOCAL-STDIO: the operator publishes `scalpstream-mcp`, a Go MCP server (binary `scalpmcp`) that a user installs and runs locally;'
  name: ScalpStream MCP Server
  slug: scalpstream
modified: '2026-10-06'
name: ScalpStream
nav: Providers
network: true
overview: 'ScalpStream is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agents, A2A, x402, and Micropayments.


  ScalpStream''s developer surface includes engineering blog, documentation, getting-started guide, pricing, authentication, changelog, sandbox, and 20 more developer resources.'
plans:
- name: ScalpStream Plans Pricing
  plan_count: 0
  slug: scalpstream-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: ScalpStream Rate Limits
  slug: scalpstream-com-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 24.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 36.0
    discoverability: 76.7
    operational_transparency: 19.0
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scalpstream-com/scalpstream-com-2026-10-11T125535.png
security:
- kind: authentication
  name: ScalpStream Authentication
  slug: scalpstream-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ScalpStream Domain Security
  slug: scalpstream-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scalpstream-com
tags:
- Company
- Agents
- A2A
- x402
- Micropayments
- MCP
- Open Data
- Product Recalls
- Air Quality
- Border Crossings
- Fuel Prices
- Market Research
- Public Safety
- Cryptocurrency
- USDC
- XRP Ledger
- llms.txt
- JSON Schema
website: https://scalpstream.com/
---
