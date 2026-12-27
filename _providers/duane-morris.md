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
- group: other
  href: https://artifacts.apis.io/duane-morris/hosts/duane-morris-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/duane-morris-hosts.yml
- group: other
  href: https://artifacts.apis.io/duane-morris/vendors/duane-morris-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/duane-morris-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.duanemorris.com/site/privacypolicy.html
- group: auth
  href: https://artifacts.apis.io/duane-morris/security/duane-morris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duane-morris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.duanemorris.com
- group: company
  title: ''
  type: About
  url: https://www.duanemorris.com/site/about.html
- group: other
  title: ''
  type: Offices
  url: https://www.duanemorris.com/site/offices.html
- group: other
  title: ''
  type: Alerts
  url: https://www.duanemorris.com/site/alerts.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.duanemorris.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/duanemorris
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duane-morris-llp
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Duane_Morris
coverage:
  checked: '2026-12-21'
  detail: The firm provides legal services and has no public API documentation.
  evidence:
  - status: 200
    url: https://www.duanemorris.com
  reason: not-a-software-company
  state: none
created: '2026-05-23'
description: Duane Morris LLP is a Philadelphia-headquartered, full-service U.S. and international law firm founded in 1904 by Russell Duane, Steven Heckscher, and Roland S. Morris. Chaired by Matthew A. Taylor, the firm describes itself as "a law firm with more than 900 attorneys in offices across the United States and internationally" — with a U.S. footprint spanning the East Coast, Texas, the Mountain West, and California, plus international offices in London, Singapore, Vietnam (Hanoi, Ho Chi Minh City), Shanghai, Myanmar, and joint ventures/alliances reaching Mexico and Latin America. An Am Law 100 firm since 2001, Duane Morris is known for depth in intellectual property (including patent prosecution and PTAB practice), trial and appellate litigation, real estate, corporate transactions, employment, healthcare, cannabis, and life sciences. The firm publishes an extensive LexBlog-powered thought-leadership network of more than 50 practice-area blogs, all of which expose RSS 2.0 feeds
  via the standard WordPress /feed/ convention. Duane Morris does not expose any public developer API, SDK, OpenAPI/AsyncAPI spec, GraphQL endpoint, webhooks, status page, or developer portal; the GitHub organization github.com/duanemorris exists but has no public repositories. The firm's only machine-readable surfaces are the RSS feeds of its blog network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duane-morris.png
layout: provider
modified: '2026-05-23'
name: Duane Morris
nav: Providers
network: true
overview: 'Duane Morris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Antitrust, Appellate, Arbitration, Banking, and Bankruptcy.


  Duane Morris'' developer surface includes engineering blog, GitHub presence, and 10 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duane-morris/duane-morris-2026-06-20T180307.png
security:
- kind: domain-security
  name: Duane Morris Domain Security
  slug: duane-morris-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: duane-morris
tags:
- Antitrust
- Appellate
- Arbitration
- Banking
- Bankruptcy
- Cannabis
- Capital Markets
- Class Action
- Construction
- Corporate
- Cybersecurity
- Privacy
- Education
- Employment Law
- Energy
- Environmental
- ESG
- Fintech
- Franchise
- Gaming
- Healthcare
- Immigration
- Insurance
- Intellectual Property
- International Arbitration
- International Law
- Labor
- Law
- Law Firms
- Legal
- Legal Services
- Life Sciences
- Litigation
- Mergers and Acquisitions
- Patents
- PFAS
- Private Equity
- Products Liability
- Real Estate
- Regulatory
- Securities
- Sports
- Sustainability
- Tax
- Technology
- Trade Secrets
- Transportation
- White Collar Defense
website: https://www.duanemorris.com
---
