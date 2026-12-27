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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) endpoint exposed at https://filtrecharbon.com/mcp for AI-assistant integrations against the FiltreCharbon product and range-hood compatibility catalogue. A sibling GraphQL
  name: FiltreCharbon MCP API
  slug: filtrecharbon-mcp-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/filtrecharbon-com/hosts/filtrecharbon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filtrecharbon-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/filtrecharbon-com/security/filtrecharbon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filtrecharbon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filtrecharbon.com/
- group: operate
  title: ''
  type: Support
  url: https://filtrecharbon.com/nous-contacter
- group: operate
  title: ''
  type: HelpCenter
  url: https://filtrecharbon.com/content/category/3-faq
- group: company
  title: ''
  type: Blog
  url: https://filtrecharbon.com/content/category/5-guides
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filtrecharbon.com/content/3-nos-conditions-generales-de-vente
- group: commercial
  title: ''
  type: LegalNotice
  url: https://filtrecharbon.com/content/29-mentions-legales
created: '2026-11-07'
description: FiltreCharbon.com is a French e-commerce retailer (trading name of IDO SAS, 67 rue de Tocqueville, 75017 Paris, SIREN 941 784 431) that sells replacement activated-carbon filters for kitchen range hoods and wine-cellar appliances. The catalog covers round, square/rectangular and universal pleated charbon filters compatible with dozens of hood brands (AEG, Bosch, De Dietrich, Elica, Electrolux, Franke, Miele, Neff, Roblin, Siemens, Smeg, Whirlpool and others), with free shipping across France and Belgium and a photo-based compatibility-check service. The site also exposes an MCP (Model Context Protocol) endpoint at /mcp for AI-assistant integrations against its product and compatibility catalogue.
layout: provider
mcp_servers:
- description: 'Remote Model Context Protocol (MCP) endpoint published by FiltreCharbon.com at

    https://filtrecharbon.com/mcp. Preflight probing (2026-11-07) reached the endpoint over HTTPS

    and parsed a JSON MCP respo'
  name: FiltreCharbon MCP Server
  slug: filtrecharbon-mcp-server
modified: '2026-11-07'
name: FiltreCharbon.com
nav: Providers
network: true
overview: 'FiltreCharbon.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Kitchen Appliances, and Range Hoods.


  FiltreCharbon.com''s developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 15.1
      score: 3.0
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 6.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FiltreCharbon.com Domain Security
  slug: filtrecharbon-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filtrecharbon-com
tags:
- Company
- E-Commerce
- Retail
- Kitchen Appliances
- Range Hoods
- Carbon Filters
- Home Appliances
- MCP
- France
website: https://filtrecharbon.com/
---
