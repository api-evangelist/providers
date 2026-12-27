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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/metrobloks/security/metrobloks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metrobloks-domain-security.yml
- group: design
  href: https://artifacts.apis.io/metrobloks/conformance/metrobloks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metrobloks-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.metrobloks.com/esg
- group: agent
  href: https://artifacts.apis.io/metrobloks/llms/metrobloks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metrobloks-llms.txt
- group: commercial
  href: https://artifacts.apis.io/metrobloks/plans/metrobloks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metrobloks-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.metrobloks.com
- group: company
  title: ''
  type: About
  url: https://www.metrobloks.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.metrobloks.com/blog
- group: company
  title: ''
  type: News
  url: https://www.metrobloks.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.metrobloks.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.metrobloks.com/channel-partners
- group: company
  title: ''
  type: Careers
  url: https://www.metrobloks.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.metrobloks.com/investors
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metrobloks.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metrobloks.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/metrobloks/terms/metrobloks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metrobloks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metrobloks/privacy/metrobloks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metrobloks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metrobloks/compliance/metrobloks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metrobloks-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/metrobloks/data-license/metrobloks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metrobloks-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: 'Metrobloks sells physical data-center capacity — halls, power, cooling and fiber cross-connects in seven metros — not software: its 54-URL Webflow sitemap contains no developer, API, docs, portal or login page at all, the "Self-Perform Interconnect" on its interconnection page is a customer pulling their own fiber rather than a software surface, and every /.well-known/* path returns a static "Invalid .well-known request" 404.'
  evidence:
  - status: 200
    url: https://www.metrobloks.com/sitemap.xml
  - status: 404
    url: https://www.metrobloks.com/openapi.json
  - status: 404
    url: https://www.metrobloks.com/llms.txt
  - status: 404
    url: https://www.metrobloks.com/.well-known/api-catalog
  - status: 404
    url: https://www.metrobloks.com/.well-known/agent-card.json
  - status: 200
    url: https://www.metrobloks.com/interconnection
  reason: not-a-software-company
  state: none
created: '2026-08-17'
description: 'Metrobloks, LLC develops and operates multi-tenant colocation data centers in underserved metropolitan markets, positioning capacity at the metro edge so that AI inference, IoT, gaming, streaming, telecom and financial workloads run closer to the users and devices that generate them. Founded by Ernest Popescu (CEO), Scott Couzens (COO), Ryan Shea (SVP Real Estate) and Alejandro Maldonado (CMO), the company came out of stealth in June 2024 with an oversubscribed $5.2M seed round led by Current Equity Partners with participation from Serena Capital, and has since announced a Eurazeo commitment of up to EUR 100 million for European expansion, a financing round led by the Canopy Generations Fund, a Kansas City joint venture with Lincoln Property Company, and a partnership with Soluna. Sites are announced or under development in Miami FL, Phoenix AZ, Detroit MI, Kansas City MO, Indianapolis IN and McAllen TX in North America, plus Paris in Europe. The product is physical: modular
  standardized halls, scalable power, air and hybrid liquid cooling with near-zero water consumption, and carrier-neutral interconnection including a self-perform cross-connect option. Metrobloks sells infrastructure, not software. It publishes no API, no developer portal, no customer self-service platform and no machine-readable specification of any kind; its only published compliance claim is a SOC 2 and SOC 3 assertion on its ESG page.'
image: https://cdn.prod.website-files.com/6608ba4eccae58b99bf07f74/66a404c6882244d7a030dca6_MB-LogoMark%40256.png
layout: provider
modified: '2026-08-17'
name: Metrobloks
nav: Providers
network: true
overview: 'Metrobloks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Colocation, Interconnection, and Edge Computing.


  Metrobloks'' developer surface includes engineering blog, product news, support, and 16 more developer resources.'
plans:
- name: Metrobloks Plans Pricing
  plan_count: 0
  slug: metrobloks-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - north-america
  previous_composite: 17.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metrobloks/metrobloks-2026-09-02T150535.png
security:
- kind: domain-security
  name: Metrobloks Domain Security
  slug: metrobloks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: metrobloks
tags:
- Company
- Data Center
- Colocation
- Interconnection
- Edge Computing
- AI Infrastructure
- Digital Infrastructure
- Cloud Infrastructure
- Low Latency
- Liquid Cooling
- Sustainability
- Commercial Real Estate
- United States
- France
website: https://www.metrobloks.com
---
