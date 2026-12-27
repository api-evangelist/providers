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
  href: https://artifacts.apis.io/sunfire/security/sunfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunfire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunfire.de/en/
- group: company
  title: ''
  type: About
  url: https://sunfire.de/en/about/
- group: other
  title: ''
  type: Products
  url: https://sunfire.de/en/products/portfolio/
- group: company
  title: ''
  type: Blog
  url: https://sunfire.de/en/newsroom/
- group: other
  title: ''
  type: MediaCenter
  url: https://sunfire.de/en/newsroom/media-center/
- group: operate
  title: ''
  type: Contact
  url: https://sunfire.de/en/contact/
- group: company
  title: ''
  type: Careers
  url: https://sunfire.de/en/career/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunfire.de/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunfire.de/en/general-conditions-of-delivery-and-purchase/
- group: other
  title: ''
  type: Imprint
  url: https://sunfire.de/en/imprint/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sunfire-gmbh/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/sunfire-stock
- group: agent
  href: https://artifacts.apis.io/sunfire/llms/sunfire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunfire-llms.txt
- group: other
  href: https://artifacts.apis.io/sunfire/privacy/sunfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunfire-privacy-policy.yml
coverage:
  checked: '2026-08-29'
  detail: Sunfire SE manufactures physical electrolyzer plant (HyLink Alkaline and HyLink SOEC modules) and sells it through a product-enquiry form; the site has 341 sitemap URLs and not one of them is a developer, docs or API page, and api./developer./docs./portal./status.sunfire.de do not resolve in DNS.
  evidence:
  - status: 404
    url: https://sunfire.de/openapi.json
  - status: 404
    url: https://sunfire.de/.well-known/api-catalog
  - status: 404
    url: https://sunfire.de/llms.txt
  - status: 200
    url: https://sunfire.de/en/products/service/
  - status: 200
    url: https://www.sunfire.de/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: 'Sunfire SE is a German hydrogen technology manufacturer headquartered in Dresden, Saxony, with additional sites in Berlin and Solingen. Founded in 2010 by Carl Berninghausen, Christian von Olshausen and Nils Aldag, and converted to a European stock corporation (SE) in 2025, the company builds industrial-scale electrolyzers and power-to-X plants that convert renewable electricity into green hydrogen and synthetic fuels. Its Sunfire-HyLink portfolio spans pressurized alkaline electrolysis (HyLink Alkaline 22 at 10 MW and HyLink Alkaline 23 at 50 MW per module, operating at 30 bar(g)) and high-temperature solid oxide electrolysis (HyLink SOEC, 10 MW modules, a claimed world-record 37.5 kWh/kg H2 efficiency), alongside FEED engineering, project delivery, maintenance and remote data-driven monitoring services. Customers and projects include RWE, Salzgitter, Neste, TotalEnergies, BASF, P2X Solutions, Nordic Ren-Gas and the Bad Lauchstaedt Energy Park. Sunfire is an industrial equipment
  manufacturer: it publishes no developer program, public API, SDK or machine-readable API contract of any kind.'
image: https://sunfire.de/logo.png
layout: provider
modified: '2026-08-29'
name: Sunfire
nav: Providers
network: true
overview: 'Sunfire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Green Hydrogen, Electrolysis, and Power-to-X.


  Sunfire''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunfire/sunfire-2026-09-02T161139.png
security:
- kind: domain-security
  name: Sunfire Domain Security
  slug: sunfire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunfire
tags:
- Company
- Energy
- Green Hydrogen
- Electrolysis
- Power-to-X
- Renewable Energy
- Industrial Manufacturing
- Hydrogen Technology
- Synthetic Fuels
- Germany
website: https://sunfire.de/en/
---
