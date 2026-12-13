---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Conceptual GraphQL schema for SL Green Realty Corp. covering Property, Building, Floor, Suite, Lease, Tenant, Occupancy, Transaction, Contact, AmenityLevel, CertificationLevel, GreenInitiative, Invest
  name: SL Green Realty Corp. GraphQL Schema
  provenance: unpublished
  slug: sl-green-realty-corp-graphql-schema
artifact_total: 12
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://slgreen.com/feed/
- group: auth
  href: https://artifacts.apis.io/sl-green-realty/security/sl-green-realty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sl-green-realty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slgreen.com
- group: company
  title: ''
  type: AboutUs
  url: https://slgreen.com/about/
- group: other
  title: ''
  type: Properties
  url: https://slgreen.com/properties/
- group: other
  title: ''
  type: Leadership
  url: https://slgreen.com/about/
- group: company
  title: ''
  type: InvestorRelations
  url: https://slgreen.com/investors/
- group: operate
  title: ''
  type: PressReleases
  url: https://slgreen.com/news/
- group: company
  title: ''
  type: Careers
  url: https://slgreen.com/careers/
- group: other
  title: ''
  type: Sustainability
  url: https://slgreen.com/sustainability/
- group: start
  title: '"My Building" tenant services portal'
  type: TenantPortal
  url: https://slgreen.com/my-building/
- group: other
  title: SEC EDGAR 10-K filings (CIK 0001040971)
  type: SECFilings
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001040971&type=10-K&dateb=&owner=include&count=40
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sl-green-realty-corp
created: '2026-05-23'
description: 'SL Green Realty Corp. (NYSE: SLG) is "Manhattan''s largest office landlord, a fully integrated real estate investment trust, or REIT, that is focused primarily on acquiring, managing and maximizing the value of Manhattan commercial properties." Founded in 1997 by Stephen L. Green (as successor to S.L. Green Properties, established 1980) and headquartered in New York City, SL Green is led by Chairman & CEO Marc Holliday. As of fiscal year-end 2024 the company reported 39 properties totaling approximately 25.3 million square feet, US$886M in revenue, US$10.47B in total assets, and 1,221 employees. The portfolio includes flagship trophy assets One Vanderbilt (1,401 ft, 1.75M sq ft, 62 stories, fully leased; home to Summit One Vanderbilt observation deck) and One Madison Avenue (2026 ULI Award for Excellence in Office Development), plus 420 Lexington Avenue, 1185 Avenue of the Americas, 1350 Avenue of the Americas, 800 Third Avenue, 825 Eighth Avenue, Worldwide Plaza, the Pershing
  Square Building, and 15 Laight Street in Tribeca. The company is the New York joint-venture partner for Caesars Palace Times Square, the proposed casino/entertainment complex at 1515 Broadway (and adjacent 1185 Avenue of the Americas redevelopment), pending issuance of one of three New York State downstate gaming licenses. Business divisions span leasing, finance, investments, construction, development, hospitality, property management, security & life safety, sustainability, and technology. SL Green publishes no public developer APIs, no OpenAPI/AsyncAPI specs, no SDKs, no developer portal, no public GitHub organization, and no public sandbox. Its tenant-facing technology surface is delivered through third-party platforms — the "My Building" tenant portal, RequestCom for building services, and ADP Workforce for recruitment — none of which expose a programmable interface attributable to SL Green. This profile documents the REIT, its portfolio, leadership, and verified absence of a public
  API footprint.'
features:
- finding: Public developer portal
  status: None — no developer.slgreen.com or equivalent
- finding: Public OpenAPI / AsyncAPI specs
  status: None published
- finding: Public REST or GraphQL APIs
  status: None — tenant services delivered via third-party portals
- finding: SDKs / CLI
  status: None published
- finding: GitHub organization
  status: None — no github.com/slgreen org found
- finding: Status page / changelog
  status: None public
- finding: Sandbox / Console
  status: None
- finding: Tenant technology surface
  status: Vendor-mediated — "My Building" portal, RequestCom, ADP Workforce
- finding: Tier rationale
  status: Tier 3 — no-apis. REIT with no programmable public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sl-green-realty.png
jsonld:
- class_count: 31
  name: Sl Green Realty Context
  property_count: 0
  slug: sl-green-realty-context
layout: provider
modified: '2026-10-06'
name: SL Green
nav: Providers
network: true
overview: 'SL Green publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Casino Development, Commercial Real Estate, Manhattan, New York City, and NYSE Listed.


  The SL Green catalog on APIs.io includes 1 JSON-LD context.'
random_paper: 15
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 8.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sl-green-realty/sl-green-realty-2026-06-20T194019.png
security:
- kind: domain-security
  name: SL Green Domain Security
  slug: sl-green-realty-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sl-green-realty
tags:
- Casino Development
- Commercial Real Estate
- Manhattan
- New York City
- NYSE Listed
- Office Leasing
- Office Properties
- Property Management
- Real Estate
- REIT
website: https://slgreen.com
---
