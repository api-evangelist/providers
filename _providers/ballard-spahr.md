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
  href: https://artifacts.apis.io/ballard-spahr/security/ballard-spahr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ballard-spahr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ballardspahr.com
- group: company
  title: ''
  type: About
  url: https://www.ballardspahr.com/about-us
- group: other
  title: ''
  type: Services
  url: https://www.ballardspahr.com/services
- group: other
  title: ''
  type: People
  url: https://www.ballardspahr.com/people
- group: other
  title: ''
  type: Offices
  url: https://www.ballardspahr.com/offices
- group: other
  title: ''
  type: Insights
  url: https://www.ballardspahr.com/insights
- group: company
  title: ''
  type: Blog
  url: https://www.consumerfinancemonitor.com
- group: other
  title: ''
  type: RSS
  url: https://www.consumerfinancemonitor.com/feed/
- group: other
  title: ''
  type: Podcast
  url: https://www.ballardspahr.com/insights/podcasts
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ballard-spahr-llp
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Ballard_Spahr
- group: operate
  title: ''
  type: Contact
  url: https://www.ballardspahr.com/contact
created: '2026-05-23'
description: Ballard Spahr LLP is a national U.S. law firm founded in 1885 and headquartered in Philadelphia. Following its January 1, 2025 combination with Seattle-based Lane Powell, the firm operates as a "nationally recognized firm of more than 750 lawyers across 18 U.S. offices" with departments in Business and Transactions, Finance, Intellectual Property, Litigation, and Real Estate. The firm has historic depth in consumer financial services, real estate, public finance, and IP, and runs widely read thought-leadership properties including the Consumer Finance Monitor blog (with public RSS feed) and the Business Better podcast. Ballard Spahr does not expose any public developer API, SDK, OpenAPI spec, or developer portal — its only machine-readable surface is the Consumer Finance Monitor RSS feed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ballard-spahr.png
layout: provider
modified: '2026-05-23'
name: Ballard Spahr
nav: Providers
network: true
overview: 'Ballard Spahr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Bankruptcy, Class Action, Commercial Litigation, and Consumer Financial Services.


  Ballard Spahr''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.63
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ballard-spahr/ballard-spahr-2026-06-20T172928.png
security:
- kind: domain-security
  name: Ballard Spahr Domain Security
  slug: ballard-spahr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ballard-spahr
tags:
- Banking
- Bankruptcy
- Class Action
- Commercial Litigation
- Consumer Financial Services
- Corporate
- CFPB
- Cybersecurity
- Privacy
- Employment Law
- Environmental
- ESG
- Finance
- Fintech
- Government Affairs
- Healthcare
- Intellectual Property
- Labor
- Law
- Law Firms
- Legal
- Legal Services
- Litigation
- Mergers and Acquisitions
- Mortgage
- Private Equity
- Public Finance
- Real Estate
- Real Estate Finance
- Regulatory
- REITs
- Securities
- Tax
- Trademarks
- White Collar Defense
website: https://www.ballardspahr.com
---
