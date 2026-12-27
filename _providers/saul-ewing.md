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
  href: https://artifacts.apis.io/saul-ewing/security/saul-ewing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saul-ewing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saul.com
- group: company
  title: ''
  type: AboutUs
  url: https://www.saul.com/about
- group: other
  title: ''
  type: Services
  url: https://www.saul.com/services
- group: other
  title: ''
  type: Locations
  url: https://www.saul.com/offices
- group: other
  title: ''
  type: People
  url: https://www.saul.com/professionals
- group: other
  title: ''
  type: Insights
  url: https://www.saul.com/insights
- group: company
  title: ''
  type: News
  url: https://www.saul.com/news
- group: other
  title: ''
  type: Alerts
  url: https://www.saul.com/alerts
- group: other
  title: ''
  type: Events
  url: https://www.saul.com/events
- group: company
  title: Construction Industry Counselor
  type: Blog
  url: https://www.saul.com/blogs/construction-industry-counselor
- group: company
  title: OZ and EB-5 Investments
  type: Blog
  url: https://www.saul.com/blogs/oz-and-eb-5-investments
- group: company
  title: Legacy Matters
  type: Blog
  url: https://www.saul.com/blogs/legacy-matters
- group: company
  title: The Friday Five
  type: Blog
  url: https://www.saul.com/blogs/friday-five
- group: company
  title: ''
  type: Careers
  url: https://www.saul.com/careers
- group: other
  title: ''
  type: Alumni
  url: https://alumni.saul.com
- group: start
  title: HighQ Client Portal
  type: ClientPortal
  url: https://www.saul.com
- group: operate
  title: ''
  type: Contact
  url: https://www.saul.com/contact-us
- group: build
  title: Saul-Ewing (empty)
  type: GitHub
  url: https://github.com/Saul-Ewing
- group: build
  title: saulewing (empty)
  type: GitHub
  url: https://github.com/saulewing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saul-ewing-llp
created: '2026-05-23'
description: Saul Ewing LLP is a U.S.-based law firm founded in 1921 as Saul, Ewing, Remick & Saul, with more than 450 attorneys across 17 U.S. offices spanning the Mid-Atlantic, Northeast, Midwest, Florida, and California. The firm serves clients across 40+ industries with practice strengths in litigation, corporate and M&A, bankruptcy and restructuring, real estate, public finance, life sciences, financial services, intellectual property, labor and employment, and cybersecurity and privacy. Saul Ewing does not publish a public developer API, SDK, OpenAPI specification, or machine-readable data product; its public technology surface is limited to its corporate website, a HighQ-powered client portal, the SEquel Alumni Portal at alumni.saul.com, employee remote-access tooling, and a small set of practice-specific blogs (Construction Industry Counselor, OZ and EB-5 Investments, Legacy Matters, The Friday Five). Two empty GitHub organizations (Saul-Ewing and saulewing) exist with zero public
  repositories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saul-ewing.png
layout: provider
modified: '2026-05-23'
name: Saul Ewing
nav: Providers
network: true
overview: 'Saul Ewing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Law Firms, Litigation, Corporate, and Mergers and Acquisitions.


  Saul Ewing''s developer surface includes product news, engineering blog, GitHub presence, and 18 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saul-ewing/saul-ewing-2026-06-20T193440.png
security:
- kind: domain-security
  name: Saul Ewing Domain Security
  slug: saul-ewing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saul-ewing
tags:
- Legal
- Law Firms
- Litigation
- Corporate
- Mergers and Acquisitions
- Bankruptcy
- Real Estate
- Public Finance
- Life Sciences
- Intellectual Property
website: https://www.saul.com
---
