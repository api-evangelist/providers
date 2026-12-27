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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/new-residential-investment/security/new-residential-investment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-residential-investment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rithmcap.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.newresi.com
- group: other
  title: ''
  type: SECFilings
  url: https://www.rithmcap.com/investors/sec-filings/default.aspx
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.rithmcap.com/investors/default.aspx
- group: operate
  title: ''
  type: PressReleases
  url: https://www.rithmcap.com/investors/news-events/press-releases/default.aspx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rithm-capital/
- group: company
  title: ''
  type: Blog
  url: https://www.rithmcap.com/news
created: 2025-05-05
description: 'New Residential Investment Corp (NYSE: NRZ) was a mortgage real estate investment trust (REIT) that **rebranded as Rithm Capital Corp (NYSE: RITM) in August 2022** to reflect its evolution from a pure mortgage REIT into a diversified global asset manager focused on real estate, credit, and financial services. Rithm Capital is headquartered in New York City, led by Chairman & CEO Michael Nierenberg, and as of 2024 reported approximately $46 billion in assets under management, ~$5.2 billion in revenue, and ~6,045 employees across its operating businesses (Newrez mortgage origination/servicing, Genesis Capital business-purpose lending, Sculptor Capital Management alternatives platform, Rithm Property Trust REIT [formerly Great Ajax], Adoor single-family rental, Crestline credit, and Elecor Properties [formerly Paramount Group] office real estate). This profile carries forward the legacy `new-residential-investment` repo identity under the API Evangelist network. The active corporate
  identity, public filings, and investor communications are at rithmcap.com. Rithm Capital and its subsidiaries operate as financial-services businesses serving institutional investors, mortgage borrowers, and real-estate sponsors. None of the public-facing Rithm Capital, Newrez, Genesis Capital, Sculptor, Rithm Property Trust, Adoor, Crestline, or Elecor Properties websites expose a public developer portal, OpenAPI specification, REST/GraphQL API, SDK, CLI, webhook system, status page, or RSS feed. There are no public GitHub organizations of substance for any of the brand surfaces (the `newrez` GitHub org exists with zero public repositories; `rithmcap` does not exist). Integration with these businesses occurs through traditional B2B mortgage / capital-markets channels, not a public API surface.'
layout: provider
modified: '2026-05-23'
name: New Residential Investment Corp (Rithm Capital)
nav: Providers
network: true
overview: 'New Residential Investment Corp (Rithm Capital) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage REIT, Real Estate Investment Trust, Asset Management, Mortgage Origination, and Mortgage Servicing.


  New Residential Investment Corp (Rithm Capital)''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/new-residential-investment/new-residential-investment-2026-06-20T190227.png
security:
- kind: domain-security
  name: New Residential Investment Corp (Rithm Capital) Domain Security
  slug: new-residential-investment-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: new-residential-investment
tags:
- Mortgage REIT
- Real Estate Investment Trust
- Asset Management
- Mortgage Origination
- Mortgage Servicing
- Alternative Investments
- Hedge Funds
- Private Credit
- Commercial Real Estate
- Single-Family Rental
- Financial Services
- Fortune 1000
website: https://www.rithmcap.com
---
