---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 3 published API entries'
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
- description: 'The Cozen O''Connor public website at cozen.com is the firm''s primary external knowledge surface, organizing attorney biographies, practice and industry pages, office locations, news and publications, '
  name: Cozen O'Connor Public Website
  slug: website
- description: Cozen O'Connor Public Strategies (copublicstrategies.com) is the firm's bipartisan government affairs and lobbying arm, representing corporations, nonprofits, trade associations, and individuals befor
  name: Cozen O'Connor Public Strategies
  slug: public-strategies
- description: Cozen O'Connor publishes an unusually broad network of practice-area blogs and podcasts hosted on LexBlog / WordPress infrastructure. Each blog is reachable at its own domain and exposes a standard Wo
  name: Cozen O'Connor LexBlog / WordPress Blog Network
  slug: blog-network
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cozen-oconnor/security/cozen-oconnor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cozen-oconnor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cozen.com
- group: company
  title: ''
  type: About
  url: https://www.cozen.com/about
- group: other
  title: ''
  type: People
  url: https://www.cozen.com/people
- group: other
  title: ''
  type: PracticesAndIndustries
  url: https://www.cozen.com/practices
- group: other
  title: ''
  type: FirmLeadership
  url: https://www.cozen.com/about/firm-leadership
- group: company
  title: ''
  type: NewsAndResources
  url: https://www.cozen.com/news-resources
- group: company
  title: ''
  type: BlogsAndPodcasts
  url: https://www.cozen.com/news-resources/blogs
- group: other
  title: ''
  type: PublicStrategies
  url: https://www.copublicstrategies.com
- group: company
  title: ''
  type: Careers
  url: https://www.cozen.com/careers
- group: other
  title: ''
  type: Diversity
  url: https://www.cozen.com/about/dei
- group: other
  title: ''
  type: ProBono
  url: https://www.cozen.com/about/pro-bono
- group: operate
  title: ''
  type: Contact
  url: https://www.cozen.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cozen-o'connor
- group: other
  title: ''
  type: WikipediaPage
  url: https://en.wikipedia.org/wiki/Cozen_O%27Connor
created: '2026-05-23'
description: Cozen O'Connor is a full-service U.S. law firm founded in 1970 and headquartered in Philadelphia, with more than 1,000 attorneys across 33+ offices in the United States, Canada, and the United Kingdom. The firm is ranked among the top 100 law firms in America and is best known for its nationally recognized subrogation, insurance, labor and employment, global corporate, intellectual property, and government relations practices. Cozen O'Connor Public Strategies, the firm's bipartisan federal, state, and local government affairs and lobbying arm, operates from Washington, D.C. and major state capitals. The firm operates an unusually broad thought-leadership network of LexBlog/WordPress-powered blogs and podcasts (subrogation, cyber law, health law, state AGs, transformative AI, OSHA, employment law, family law, property insurance, casualty coverage, real estate / land use, professional responsibility, and a Public Strategies feed), each of which exposes a standard `/feed/` RSS
  endpoint. Cozen O'Connor does not operate a public developer program, REST/GraphQL API, SDK ecosystem, or GitHub organization. This profile catalogs the firm's public-facing knowledge surface — practice and industry pages, attorney directory, ancillary businesses, lobbying arm, and the blog/podcast RSS network — rather than a developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cozen-oconnor.png
layout: provider
modified: '2026-05-23'
name: Cozen O'Connor
nav: Providers
network: true
overview: Cozen O'Connor is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Am Law 100, Corporate Law, Government Affairs, Insurance Law, and Intellectual Property.
random_paper: 34
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 16.6
      score: 4.0
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.36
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
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cozen-oconnor/cozen-oconnor-2026-06-20T175152.png
security:
- kind: domain-security
  name: Cozen O'Connor Domain Security
  slug: cozen-oconnor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cozen-oconnor
tags:
- Am Law 100
- Corporate Law
- Government Affairs
- Insurance Law
- Intellectual Property
- Labor And Employment
- Law
- Law Firms
- Legal Services
- Litigation
- Lobbying
- Professional Services
- Public Strategies
- Real Estate
- Subrogation
- Thought Leadership
website: https://www.cozen.com
---
