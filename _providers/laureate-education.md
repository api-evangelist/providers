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
api_count: 2
apis:
- description: Laureate Education does not expose a public developer API, OpenAPI specification, SDK, CLI, webhook, GraphQL endpoint, status page or changelog. This entry documents the company's public corporate sur
  name: Laureate Education Corporate Surface
  slug: laureate-education-corporate-surface
- description: Private Mexican university with more than 59 years of academic operations, 13 physical campuses across CDMX, State of Mexico, Guadalajara, León, Querétaro, Monterrey and Puebla, plus an online offerin
  name: Universidad Tecnológica de México (UNITEC)
  slug: universidad-tecnológica-de-méxico-unitec
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://laureate.net
- group: auth
  href: https://artifacts.apis.io/laureate-education/security/laureate-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laureate-education-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.laureate.net/
- group: other
  title: ''
  type: Leadership
  url: https://www.laureate.net/leadership/
- group: operate
  title: ''
  type: Contact
  url: https://www.laureate.net/contact/
- group: auth
  title: ''
  type: Compliance
  url: https://www.laureate.net/ethics-and-compliance/
- group: other
  title: ''
  type: ProductPage
  url: https://uvm.mx/
- group: other
  title: ''
  type: ProductPage
  url: https://www.unitec.mx/
- group: other
  title: ''
  type: ProductPage
  url: https://www.upc.edu.pe/
- group: other
  title: ''
  type: ProductPage
  url: https://www.upn.edu.pe/
- group: other
  title: ''
  type: ProductPage
  url: https://www.cibertec.edu.pe/
created: '2026-05-22'
description: 'Laureate Education, Inc. is a for-profit higher-education network founded in 1989 as Sylvan Learning Systems and renamed Laureate Education in May 2004. At its 2017 IPO peak the company operated more than 200 campuses across 28 countries serving over one million students; it became only the third B Corporation to go public when it listed on NASDAQ (ticker: LAUR) on 1 February 2017. Between 2018 and 2021 Laureate executed one of the largest sector-wide divestiture programs in the history of higher education, exiting Brazil (sold to Ânima Holding for ~$765M), the United States (Walden University sold to Adtalem for $1.48B), Australia / New Zealand (sold to Strategic Education), Chile (Universidad Andrés Bello transferred to Fundación Educación y Cultura in September 2020), Spain, Portugal, Morocco, Turkey, Malaysia, China, Italy, Cyprus and the United Kingdom — returning $1.29B to shareholders in October 2021. After the divestiture cycle Laureate continued as a pure-play Mexico
  / Peru operator with five remaining institutions and approximately 460,000 students. In May 2024 the company was acquired by an investor group led by the International Finance Corporation (IFC, a member of the World Bank Group) and Sterling Capital, taking Laureate Education private and delisting it from NASDAQ. The company is headquartered at 1000 Brickell Avenue, Suite 715, Miami, FL. Laureate does not publish a public developer API, OpenAPI specification, SDK, webhook surface, or status page. There is no Laureate Education GitHub organization. This profile therefore captures the corporate surface — institutions, divestiture history, leadership, investor status, news — rather than a programmable interface. The five remaining campus-network institutions each publish their own consumer-facing websites (UVM, UNITEC in Mexico; UPC, UPN, Cibertec in Peru) but none expose machine-readable APIs documented from the parent.'
image: https://kinlane-images.s3.amazonaws.com/apievangelist/api-evangelist/api-evangelist-logo.png
layout: provider
modified: '2026-09-16'
name: Laureate Education
nav: Providers
network: true
overview: 'Laureate Education is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, For Profit Education, University Network, and Mexico.


  Laureate Education''s developer surface includes developer portal and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 18.4
      score: 8.8
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.59
  coverage:
    artifact_dirs: 3
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    - peru
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laureate-education/laureate-education-2026-06-20T184332.png
security:
- kind: domain-security
  name: Laureate Education Domain Security
  slug: laureate-education-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: laureate-education
tags:
- Education
- Higher Education
- For Profit Education
- University Network
- Mexico
- Peru
- Latin America
- Private Equity
- B Corporation
- Take Private
website: https://laureate.net
---
