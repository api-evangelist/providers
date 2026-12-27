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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cohesion/security/cohesion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cohesion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cohesionplatform.com/
created: '2026-07-17'
description: Cohesion is a New York City-based financial intelligence company (Y Combinator, Spring 2026) building AI agents that automate investment research for hedge funds and institutional investors. The platform continuously monitors public companies across earnings reports, news, podcasts, and social media such as X/Twitter to surface differentiated investing signals that fundamental equity analysts would otherwise spend hours a week tracking manually. Founded by Devon Krapcho (CEO), Matthew McBrien, and Matt Munns, its agents are used by 10+ long/short and long-only equity funds managing over $10 billion in assets. Marketed as "Modern Intelligence for Finance," Cohesion currently ships only a single-page marketing site with no public API, developer portal, documentation, or SDKs; this profile captures its verified company identity as an API Evangelist network lead.
image: https://cohesionplatform.com/favicon-32x32.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cohesionplatform.com over HTTP.
  name: Cohesion MCP Server
  slug: cohesion
modified: '2026-07-18'
name: Cohesion
nav: Providers
network: true
overview: Cohesion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment Research, AI Agents, and Hedge Funds.
random_paper: 16
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cohesion/cohesion-2026-07-25T210021.png
security:
- kind: domain-security
  name: Cohesion Domain Security
  slug: cohesion-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cohesion
tags:
- Company
- Fintech
- Investment Research
- AI Agents
- Hedge Funds
- Financial Intelligence
- Institutional Investors
website: https://cohesionplatform.com/
---
