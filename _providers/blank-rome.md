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
api_count: 1
apis:
- description: The Blank Rome public website at blankrome.com is the firm's primary external knowledge surface, organizing attorney biographies, practice and industry pages, office locations, client alerts, publicat
  name: Blank Rome Public Website
  slug: website
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/blank-rome/security/blank-rome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blank-rome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blankrome.com
- group: company
  title: ''
  type: About
  url: https://www.blankrome.com/about
- group: other
  title: ''
  type: People
  url: https://www.blankrome.com/people
- group: other
  title: ''
  type: Services
  url: https://www.blankrome.com/services
- group: other
  title: ''
  type: Offices
  url: https://www.blankrome.com/offices
- group: company
  title: ''
  type: NewsAndEvents
  url: https://www.blankrome.com/news-and-events
- group: other
  title: ''
  type: Publications
  url: https://www.blankrome.com/publications
- group: other
  title: ''
  type: Mainbrace
  url: https://www.blankrome.com/publications/mainbrace
- group: other
  title: ''
  type: GovernmentRelations
  url: https://www.blankromegr.com
- group: company
  title: ''
  type: Careers
  url: https://www.blankrome.com/careers
- group: other
  title: ''
  type: Diversity
  url: https://www.blankrome.com/diversity
- group: other
  title: ''
  type: ProBono
  url: https://www.blankrome.com/pro-bono
- group: operate
  title: ''
  type: Contact
  url: https://www.blankrome.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blank-rome-llp
- group: other
  title: ''
  type: WikipediaPage
  url: https://en.wikipedia.org/wiki/Blank_Rome
created: '2026-05-23'
description: Blank Rome LLP is an Am Law 100 U.S. law firm founded in 1946 and headquartered in Philadelphia, with approximately 600+ attorneys across roughly 14 U.S. offices plus an international presence (Shanghai). The firm provides comprehensive legal and government-advocacy services across commercial and corporate litigation, corporate / M&A and finance, restructuring and bankruptcy, government contracts, intellectual property, labor and employment, real estate, tax, white-collar defense, matrimonial and family law, and a nationally recognized maritime and international trade practice. Blank Rome Government Relations LLC, the firm's affiliated lobbying arm, operates from Washington, D.C. The firm publishes practice-area client alerts, the Mainbrace maritime newsletter, and industry insights through its website's News & Events and Publications sections. Blank Rome does not operate a public developer program, REST/GraphQL API, SDK ecosystem, or GitHub organization; this profile catalogs
  the firm's public-facing knowledge surface (practice pages, newsletters, alerts) rather than a developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blank-rome.png
layout: provider
modified: '2026-07-25'
name: Blank Rome
nav: Providers
network: true
overview: Blank Rome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Am Law 100, Corporate Law, Government Affairs, Government Contracts, and Intellectual Property.
random_paper: 0
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blank-rome/blank-rome-2026-10-11T183731.png
security:
- kind: domain-security
  name: Blank Rome Domain Security
  slug: blank-rome-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blank-rome
tags:
- Am Law 100
- Corporate Law
- Government Affairs
- Government Contracts
- Intellectual Property
- Labor And Employment
- Law
- Law Firms
- Legal Services
- Litigation
- Lobbying
- Maritime Law
- Professional Services
- Restructuring
- Tax
- White Collar Defense
website: https://www.blankrome.com
---
