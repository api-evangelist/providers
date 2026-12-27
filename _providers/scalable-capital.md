---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://de.scalable.capital/en/newsroom
- group: company
  title: ''
  type: Website
  url: https://de.scalable.capital/en
- group: operate
  title: ''
  type: Support
  url: https://help.scalable.capital/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://de.scalable.capital/en/privacy
- group: auth
  href: https://artifacts.apis.io/scalable-capital/security/scalable-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalable-capital-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/scalable-capital/well-known/scalable-capital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalable-capital-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalable-capital/privacy/scalable-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scalable-capital-privacy-policy.yml
created: '2026-07-17'
description: Scalable Capital is a Munich-based digital investment platform and licensed bank operating across Germany, Austria, Italy, France, Spain and the Netherlands. It offers a self-directed neobroker for trading stocks, ETFs, bonds, funds, crypto and derivatives, automated Wealth (robo-advisory) portfolio management, ETF and stock savings plans, an interest-bearing overnight cash account, and credit services. Backed by Balderton Capital and HV Capital, Scalable Capital serves retail investors through consumer web and mobile applications; it does not currently publish a public developer API, developer portal, or OpenAPI specification. This profile was added to the API Evangelist network as a portfolio-lead stub and enriched via public-surface probes.
image: https://de.scalable.capital/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scalable.capital over HTTP.
  name: Scalable Capital MCP Server
  slug: scalable-capital
modified: '2026-10-06'
name: Scalable Capital
nav: Providers
network: true
overview: 'Scalable Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Neobroker, and Wealth Management.


  Scalable Capital''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 20.4
      score: 6.6
      weight: 0.15
    base: 8.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scalable-capital/scalable-capital-2026-09-02T154500.png
security:
- kind: domain-security
  name: Scalable Capital Domain Security
  slug: scalable-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalable-capital
tags:
- Company
- Financial Services
- Fintech
- Neobroker
- Wealth Management
- Investing
- Banking
- ETFs
- Robo-Advisory
website: https://de.scalable.capital/en
---
