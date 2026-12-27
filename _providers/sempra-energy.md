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
  - authentication
  - rate-limits
  - security
  - '{''url'': ''https://www.sempra-energy.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.sempra.com/ — a different registrable domain (sempra-energy.com -> sempra.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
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
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sempra Energy runs a Google Apigee API program. api.sempra.com is the Apigee runtime gateway — an unrouted request returns the genuine Apigee messaging.adaptors.http.flow.ApplicationNotFound JSON faul
  name: Sempra Developer Portal APIs
  slug: sempra-developer-portal-apis
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/sempra-energy/security/sempra-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sempra-energy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sempra-energy/plans/sempra-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sempra-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sempra-energy/rate-limits/sempra-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sempra-energy-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sempra-energy/llms/sempra-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sempra-energy-llms.txt
- group: auth
  href: https://artifacts.apis.io/sempra-energy/authentication/sempra-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sempra-energy-authentication.yml
- group: design
  href: https://artifacts.apis.io/sempra-energy/errors/sempra-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sempra-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sempra-energy/conventions/sempra-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sempra-energy-conventions.yml
- group: build
  href: https://artifacts.apis.io/sempra-energy/packages/sempra-energy-packages.yml
  title: ''
  type: Packages
  url: packages/sempra-energy-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sempra.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sempra
- group: company
  title: ''
  type: Website
  url: https://www.sempra-energy.com
coverage:
  checked: '2026-08-28'
  detail: 'Sempra Energy''s Google Apigee developer portal at developer.sempra.com is publicly reachable and invites developers to "sign up today and start using Sempra APIs", but its own anonymous catalog endpoint /portals/api/sites/sempra-prod/liveportal/apis answers HTTP 200 with "apiDocs": [] and "apiProducts": [] — not one API product is published to unauthenticated visitors, so the contract, reference and operation list exist only behind portal registration and login. A live proxy is routed at https://api.sempra.com/v1 and answers every anonymous request with an Apigee oauth.v2.InvalidAccessToken 401, so the API is real and callable — just not by anyone who has not been issued a token through that portal.'
  evidence:
  - status: 200
    url: https://developer.sempra.com/portals/api/sites/sempra-prod/liveportal/apis
  - status: 200
    url: https://developer.sempra.com/portals/api/sites/sempra-prod/liveportal/menus
  - status: 401
    url: https://api.sempra.com/v1/graphql
  - status: 404
    url: https://api.sempra.com/
  - status: 200
    url: https://www.sempra.com/robots.txt
  - status: 403
    url: https://www.sempra.com/.well-known/security.txt
  reason: partner-login
  state: gated
created: '2026-03-24'
description: Sempra Energy is a San Diego-headquartered North American energy infrastructure holding company and a Fortune 500 constituent, operating regulated utilities and energy infrastructure across California, Texas and Mexico. Its businesses include San Diego Gas & Electric and Southern California Gas Company in California, Oncor Electric Delivery in Texas, and Sempra Infrastructure, which develops LNG export terminals, natural gas pipelines and renewable generation in North America. Sempra operates a Google Apigee API program — an API gateway at api.sempra.com and a developer portal at developer.sempra.com inviting developers to "sign up today and start using Sempra APIs" — but publishes no API product, contract or reference to unauthenticated visitors, so the entire integration surface sits behind portal registration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sempra-energy.png
layout: provider
modified: '2026-08-28'
name: Sempra Energy
nav: Providers
network: true
overview: 'Sempra Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Energy, Utilities, Natural Gas, and Electricity.


  Sempra Energy''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Sempra Energy Plans Pricing
  plan_count: 0
  slug: sempra-energy-plans-pricing
press:
- date: ''
  title: <a href="https://www.sempra.com/newsroom/press-releases/sempra-reports-first-quarter-2026-results" hreflang="en">Sempra Reports First-Quarter 2026 Results</a>
  url: https://www.sempra.com/newsroom/press-releases/sempra-reports-first-quarter-2026-results
- date: ''
  title: <a href="https://www.sempra.com/newsroom/press-releases/regional-natural-gas-storage-helped-southern-californians-avoid-over-120" hreflang="en">Regional Natural Gas Storage Helped Southern Californians Avoid Over $120 Million In Energy Costs During Winter Storm Fern</a>
  url: https://www.sempra.com/newsroom/press-releases/regional-natural-gas-storage-helped-southern-californians-avoid-over-120
- date: ''
  title: Sempra Provides Strategic Update And Financial Outlook ...
  url: https://www.prnewswire.com/news-releases/sempra-provides-strategic-update-and-financial-outlook-at-virtual-investor-day-301321509.html
- date: ''
  title: <a href="https://www.sempra.com/newsroom/spotlight-articles/sempra-ceo-jeffrey-w-martin-advancing-americas-economic-competitiveness" hreflang="en">Advancing America’s Economic Competitiveness</a>
  url: https://www.sempra.com/newsroom/spotlight-articles/sempra-ceo-jeffrey-w-martin-advancing-americas-economic-competitiveness
- date: ''
  title: Sempra Energy and National Renewable ...
  url: https://www.sempra.com/sempra-energy-and-national-renewable-energy-laboratory-collaborate-advance-future-net-zero-energy
- date: ''
  title: <a href="https://www.sempra.com/newsroom/press-releases/sempra-declares-common-dividend-4" hreflang="en">Sempra Declares Common Dividend</a>
  url: https://www.sempra.com/newsroom/press-releases/sempra-declares-common-dividend-4
- date: ''
  title: <a href="https://www.sempra.com/newsroom/spotlight-articles/jeffrey-w-martin-cnbc-mad-money-interview" hreflang="en">Sempra Chairman and CEO Jeffrey W. Martin speaks with Jim Cramer on CNBC’s Mad Money </a>
  url: https://www.sempra.com/newsroom/spotlight-articles/jeffrey-w-martin-cnbc-mad-money-interview
- date: ''
  title: February 27, 2020 Sempra Energy ...
  url: https://www.sec.gov/Archives/edgar/data/0000086521/000008652120000003/ex9912019123110-k.htm
random_paper: 23
rate_limits:
- limit_count: 0
  name: Sempra Energy Rate Limits
  slug: sempra-energy-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 13.2
      score: 4.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sempra-energy/sempra-energy-2026-10-11T125706.png
security:
- kind: authentication
  name: Sempra Energy Authentication
  slug: sempra-energy-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Sempra Energy Domain Security
  slug: sempra-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sempra-energy
tags:
- Fortune 500
- Energy
- Utilities
- Natural Gas
- Electricity
- Energy Infrastructure
- LNG
- Apigee
website: https://www.sempra-energy.com
---
