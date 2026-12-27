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
  href: https://artifacts.apis.io/nobroker/security/nobroker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nobroker-domain-security.yml
- group: build
  href: https://artifacts.apis.io/nobroker/packages/nobroker-packages.yml
  title: ''
  type: Packages
  url: packages/nobroker-packages.yml
- group: agent
  href: https://artifacts.apis.io/nobroker/llms/nobroker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nobroker-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.nobroker.in
- group: company
  title: ''
  type: Blog
  url: https://www.nobroker.in/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.nobroker.in/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nobroker.in/nb/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nobroker.in/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nobroker.in/privacy
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/nobroker-stock
- group: commercial
  href: https://artifacts.apis.io/nobroker/terms/nobroker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nobroker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nobroker/privacy/nobroker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nobroker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nobroker/eligibility/nobroker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nobroker-eligibility.yml
coverage:
  checked: '2026-08-04'
  detail: NoBroker ships only end-user web and mobile products — there is no developer portal, api./developer./docs.nobroker.in do not resolve at all, and the application endpoints the site itself calls under /api/v1 through /api/v5 are explicitly Disallow-ed in robots.txt; every /.well-known/* path on www.nobroker.in answers 200 with the Angular app shell rather than a document.
  evidence:
  - status: 0
    url: https://developer.nobroker.in/
  - status: 404
    url: https://www.nobroker.in/openapi.json
  - status: 200
    url: https://www.nobroker.in/robots.txt
  - status: 200
    url: https://www.nobroker.in/.well-known/agent-card.json
  - status: 404
    url: https://www.nobrokerhood.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: 'NoBroker Technologies Solutions Pvt Ltd is an Indian proptech company, founded in 2013 and headquartered in Bengaluru, that operates a brokerage-free real estate marketplace connecting property owners directly with tenants and buyers across Indian metros. Beyond listings for flats, houses, villas, plots, PGs and commercial space, NoBroker sells adjacent home services — rental and lease agreement drafting, legal assistance, packers and movers, painting and cleaning, home loans and rent payments — and operates NoBrokerHood, a gated-community and housing-society management / ERP product covering visitor management, billing, accounting and complaints. NoBroker became India''s first proptech unicorn in 2021. The company ships software only as an end-user web and mobile product: as of this profile it publishes no public developer program, no API reference and no machine-readable specification, and its application endpoints under /api/v1..v5 are explicitly disallowed in robots.txt.'
image: https://assets.nobroker.in/static/img/logo.png
layout: provider
modified: '2026-08-04'
name: NoBroker
nav: Providers
network: true
overview: 'NoBroker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Property Rental, and Marketplace.


  NoBroker''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nobroker/nobroker-2026-08-07T185407.png
security:
- kind: domain-security
  name: NoBroker Domain Security
  slug: nobroker-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nobroker
tags:
- Company
- Real Estate
- PropTech
- Property Rental
- Marketplace
- Home Services
- Society Management
- India
website: https://www.nobroker.in
---
