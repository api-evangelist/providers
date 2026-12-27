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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/finkargo/security/finkargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finkargo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finkargo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.finkargo.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.finkargo.com.co/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.finkargo.com.co/auth/login
- group: operate
  title: ''
  type: Support
  url: https://docs.google.com/forms/d/e/1FAIpQLSd3ZIYsNEnMDa7rRWDs1ZfX9egMI9Izx-jFX5lx4JZZzgSMhA/viewform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finkargo.com/termsandconditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finkargo.com/politicas_privacidad/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finkargo
- group: agent
  href: https://artifacts.apis.io/finkargo/llms/finkargo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finkargo-llms.txt
created: '2026-07-17'
description: Finkargo is a Latin American foreign-trade commerce platform that helps importers overcome the operational and financial barriers to growing their import businesses. Its product suite spans Paga (alternative supplier financing with revolving USD credit lines and 30-150 day terms), Analiza (market-intelligence dashboards that turn trade data into strategic decisions), Verifica (global supplier verification for product quality and legitimacy), and Protege (warehouse-to-warehouse cargo insurance). Operating across Colombia and Mexico and backed by QED Investors, Finkargo digitizes the full import-operations lifecycle from evaluating suppliers and planning imports to financing, transport, and arrival. Finkargo does not currently publish a public developer API or OpenAPI specification; this profile captures the company's public product, legal, and security surfaces.
image: https://static.finkargo.com/finkargo/favicon.ico
layout: provider
modified: '2026-07-19'
name: Finkargo
nav: Providers
network: true
overview: 'Finkargo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Trade Finance, Supply Chain, and Import Financing.


  Finkargo''s developer surface includes engineering blog, signup flow, support, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finkargo/finkargo-2026-07-25T214525.png
security:
- kind: domain-security
  name: Finkargo Domain Security
  slug: finkargo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finkargo
tags:
- Company
- Fintech
- Trade Finance
- Supply Chain
- Import Financing
- Working Capital
- Latin America
- Insurance
website: https://www.finkargo.com/
---
