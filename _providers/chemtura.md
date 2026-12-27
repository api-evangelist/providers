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
  href: https://artifacts.apis.io/chemtura/security/chemtura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chemtura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lanxess.com
- group: other
  title: LANXESS
  type: ParentOrganization
  url: https://lanxess.com
- group: other
  title: ''
  type: ProductSearch
  url: https://lanxess.com/en/products/product-search
- group: company
  title: ''
  type: InvestorRelations
  url: https://lanxess.com/en/investors
- group: other
  title: ''
  type: Sustainability
  url: https://lanxess.com/en/sustainability
- group: company
  title: ''
  type: Careers
  url: https://career.lanxess.com
- group: company
  title: ''
  type: Newsroom
  url: https://lanxess.com/en/media/press-releases
- group: operate
  title: ''
  type: Contact
  url: https://lanxess.com/en/company/contact-search
- group: other
  title: BusinessSegments
  type: BusinessSegments
  url: ''
- group: other
  title: Products
  type: Products
  url: ''
created: '2026-03-23'
description: Chemtura Corporation was a global specialty chemicals company that developed, manufactured, and marketed chemical intermediates, additives, specialty chemicals, urethanes, organometallics, and modern plastics. In April 2017, Chemtura was acquired by LANXESS AG, the German specialty chemicals company headquartered in Cologne, and its operations were integrated into LANXESS's Performance Materials and other business segments. Chemtura products are now marketed and supported through LANXESS, which continues to serve agriculture, animal care, mobility, consumer goods, electrical and electronics, energy, food, and healthcare end markets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chemtura.png
layout: provider
modified: '2026-04-23'
name: Chemtura
nav: Providers
network: true
overview: Chemtura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acquired, Additives, Chemical Intermediates, Chemicals, and Cologne.
press:
- date: ''
  title: Terence Tan - IT & Operations
  url: https://sg.linkedin.com/in/terence-tan-6b88594
- date: ''
  title: 'Artificial Intelligence Safety and Research: Anthropic ...'
  url: https://www.orrick.com/en/News/2023/06/Artificial-Intelligence-Safety-and-Research
- date: ''
  title: KIK Custom Products Acquires BioLab/Bayrol Consumer ...
  url: https://www.prnewswire.com/news-releases/kik-custom-products-acquires-biolabbayrol-consumer-products-business-from-chemtura-238442061.html
- date: ''
  title: can artificial intelligence arbitrate Investor-State disputes? ...
  url: https://www.nzlii.org/nz/journals/UOtaLawTD/2024/3.html
- date: ''
  title: PA-CHEMTURA-CORPORATION | Business Wire
  url: https://via.ritzau.dk/pressemeddelelse/9995980/pa-chemtura-corporation?publisherId=90456
random_paper: 17
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/chemtura/chemtura-2026-06-20T174259.png
security:
- kind: domain-security
  name: Chemtura Domain Security
  slug: chemtura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chemtura
tags:
- Acquired
- Additives
- Chemical Intermediates
- Chemicals
- Cologne
- Germany
- LANXESS
- Lubricants
- Performance Materials
- Specialty Chemicals
- Urethanes
- Fortune 1000
website: https://lanxess.com
---
