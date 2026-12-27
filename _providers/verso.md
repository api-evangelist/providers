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
api_count: 3
apis:
- description: Coated groundwood and coated freesheet paper grades used by magazine publishers, catalog retailers, and commercial printers. Legacy Verso brands and grades are now produced and sold through Billerud A
  name: Verso Coated Paper
  slug: verso-coated-paper
- description: Specialty paper products including label stock, release liners, technical papers, and packaging papers manufactured at the former Verso mill network across Wisconsin, Michigan, and Minnesota, now oper
  name: Verso Specialty Paper
  slug: verso-specialty-paper
- description: Market pulp products historically produced at integrated mill sites in the Verso footprint, now part of Billerud Americas' North American pulp and paper supply.
  name: Verso Pulp
  slug: verso-pulp
artifact_total: 17
common:
- group: company
  title: ''
  type: Blog
  url: https://www.billerud.com/press--news/news
- group: auth
  href: https://artifacts.apis.io/verso/security/verso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verso-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verso/security/verso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verso-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/billerud
- group: company
  title: ''
  type: Website
  url: https://www.billerud.com
created: '2026-05-22'
description: 'Verso Corporation (NYSE: VRS) was a North American producer of coated papers including coated groundwood, coated freesheet, and specialty products used in magazines, catalogs, commercial print, books, and packaging. Headquartered in Miamisburg, Ohio, Verso operated mills in Wisconsin Rapids (Wisconsin), Escanaba (Michigan), Duluth (Minnesota), and historically Luke (Maryland). In March 2022, Swedish pulp and paper group BillerudKorsnäs (now Billerud) completed its acquisition of Verso for $825 million in cash, taking the company private and rebranding it as Billerud Americas Corporation. The Verso standalone brand, ticker, and corporate web presence have been retired; ongoing North American operations, paper grades, and customer relationships now sit inside Billerud''s global business.'
features:
- description: Coated mechanical paper grades engineered for magazines, catalogs, inserts, and high-volume commercial print runs requiring strong print quality at competitive basis weights.
  name: Coated Groundwood Paper
- description: Higher-end coated freesheet grades for premium magazines, annual reports, marketing collateral, and book publishing applications.
  name: Coated Freesheet Paper
- description: Label papers, release liners, and technical specialty grades supporting packaging converters and industrial print customers across North America.
  name: Specialty And Technical Papers
- description: Pulp and paper mills in Wisconsin Rapids (WI), Escanaba (MI), and Duluth (MN) providing integrated fiber sourcing, pulping, and paper production.
  name: Integrated Mill Network
- description: Market pulp output from integrated mills supplying internal paper machines and external pulp buyers.
  name: Market Pulp Supply
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verso.png
integrations:
- description: Verso Corporation was acquired by Swedish pulp and paper group BillerudKorsnäs (now Billerud) in March 2022 for $825 million in cash and rebranded as Billerud Americas Corporation. The Verso standalone brand, NYSE listing (VRS), and corporate website have been retired.
  name: Billerud Americas Corporation
- description: Former Verso mill network in Wisconsin, Michigan, and Minnesota now sits inside Billerud's global pulp and paper portfolio alongside European operations focused on primary fiber-based packaging materials.
  name: Billerud Global Operations
layout: provider
modified: '2026-10-06'
name: Verso Corporation
nav: Providers
network: true
overview: 'Verso Corporation is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Paper, Coated Paper, Specialty Paper, Pulp, and Manufacturing.


  Verso Corporation''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verso/verso-2026-06-20T200945.png
security:
- kind: domain-security
  name: Verso Corporation Domain Security
  slug: verso-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Verso Corporation Vulnerability Disclosure
  slug: verso-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verso
tags:
- Paper
- Coated Paper
- Specialty Paper
- Pulp
- Manufacturing
- Publishing
- Packaging
use_cases:
- description: Coated groundwood and freesheet grades supplied to North American magazine publishers for editorial and advertising print.
  name: Magazine Publishing
- description: High-brightness coated papers used in retail catalogs, weekly inserts, and direct mail marketing campaigns.
  name: Catalog And Retail Inserts
- description: Coated grades supplied to commercial printers for brochures, annual reports, and marketing collateral.
  name: Commercial Print
- description: Specialty book grades supporting trade and educational publishers.
  name: Book Publishing
- description: Specialty release and label papers feeding packaging converters serving consumer goods, food, and industrial markets.
  name: Label And Packaging Converting
website: https://www.billerud.com
---
