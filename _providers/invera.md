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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://invera.io
- group: company
  title: ''
  type: AboutUs
  url: https://invera.io/conocenos
- group: operate
  title: ''
  type: Support
  url: https://invera.io/contactanos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invera
- group: company
  title: ''
  type: LinkedIn
  url: https://ar.linkedin.com/company/invera-io
- group: company
  title: ''
  type: Twitter
  url: https://x.com/invera_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@invera_io
- group: auth
  href: https://artifacts.apis.io/invera/security/invera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invera-domain-security.yml
created: '2026-07-17'
description: Invera is a Cordoba, Argentina fintech founded in 2016 that provides embedded investment and brokerage infrastructure to banks, fintechs, and financial institutions across Latin America. Originally a B2C robo-advisor, it pivoted into a B2B technology provider whose proprietary investment core (200,000+ development hours) powers three products - InvWallet (embedded investing that turns any monetary account into an investment account), Rocket (an investment-management platform that integrates with core banking systems and automates operations), and InvBroker (a portfolio-management and trading platform for clients and investment advisors). Invera exposes its capabilities through APIs and institution-agnostic infrastructure, with a stated mission of turning 10 million Latin Americans into investors. It is backed by 500 Global (500 LatAm B18).
image: https://invera.io/invera-favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.invera.io over HTTP; 13 tools listed.
  name: Invera MCP Server
  slug: invera
modified: '2026-07-19'
name: Invera
nav: Providers
network: true
overview: 'Invera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Brokerage, and Embedded Finance.


  Invera''s developer surface includes support, YouTube channel, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 6.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invera/invera-2026-07-25T222738.png
security:
- kind: domain-security
  name: Invera Domain Security
  slug: invera-domain-security
  summary_line: TLSv1.3 · DMARC
slug: invera
tags:
- Company
- Fintech
- Investing
- Brokerage
- Embedded Finance
- WealthTech
- Financial Services
- Latin America
- Argentina
website: https://invera.io
---
