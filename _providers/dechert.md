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
  href: https://artifacts.apis.io/dechert/security/dechert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dechert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dechert.com
- group: company
  title: ''
  type: About
  url: https://www.dechert.com/about.html
- group: other
  title: ''
  type: Services
  url: https://www.dechert.com/services.html
- group: other
  title: ''
  type: Offices
  url: https://www.dechert.com/about/offices.html
- group: other
  title: ''
  type: Insights
  url: https://www.dechert.com/knowledge.html
- group: other
  title: ''
  type: Subscribe
  url: https://info.dechert.com/17/4315/forms/preference-form.asp
- group: other
  title: ''
  type: Podcasts
  url: https://www.dechert.com/knowledge/podcasts.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dechert
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Dechert
- group: operate
  title: ''
  type: Contact
  url: https://www.dechert.com/contact.html
created: '2026-05-23'
description: Dechert LLP is a global law firm founded in 1875 and headquartered in Philadelphia, Pennsylvania, with "more than 900 lawyers" across 22 offices in the United States, Europe, the Middle East, and Asia (Wikipedia cites roughly 1,000 attorneys in 20 offices; the firm itself emphasizes a global footprint spanning the U.S., Europe, Asia, and the Middle East). The firm is known for market-leading practices in financial services and investment management, private equity, private credit, mergers and acquisitions, international arbitration, intellectual property, life sciences, white collar enforcement, and antitrust. Dechert publishes deep thought-leadership through its OnPoint series, Crypto Bytes, FSR Radar, THE CRED, and ReTorts; produces multiple podcasts (Dechert 4 Real, Committed Capital, Dechert On Reg); and operates proprietary information platforms including DAMITT (Dechert Antitrust Merger Investigation Timing Tracker), World Compass, World Passport, Dechert Direct, and a
  Box Portal. Despite these data-driven products, Dechert does not expose any public developer API, SDK, OpenAPI specification, GraphQL endpoint, webhook surface, status page, changelog, or developer portal, and does not publish an RSS feed for OnPoint or any blog series — its only public-facing subscription mechanism is an email preference form.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dechert.png
layout: provider
modified: '2026-05-23'
name: Dechert
nav: Providers
network: true
overview: Dechert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Antitrust, Arbitration, Artificial Intelligence, Asset Management, and Banking.
random_paper: 15
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.67
      facet: regulatory
      mean: 20.4
      score: 2.6
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.15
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dechert/dechert-2026-06-20T175751.png
security:
- kind: domain-security
  name: Dechert Domain Security
  slug: dechert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dechert
tags:
- Antitrust
- Arbitration
- Artificial Intelligence
- Asset Management
- Banking
- CLOs
- Competitions
- Corporate
- Crisis Management
- Cryptocurrency
- Cybersecurity
- Privacy
- Employee Benefits
- Enforcement
- ESG
- Financial Restructuring
- Financial Services
- Fintech
- Global Finance
- Government Contracts
- Intellectual Property
- International Arbitration
- Investigations
- Investment Management
- Law
- Law Firms
- Legal
- Legal Services
- Life Sciences
- Litigation
- Mergers and Acquisitions
- National Security
- Permanent Capital
- Pharmaceuticals
- Private Client
- Private Credit
- Private Equity
- Product Liability
- Real Estate
- Regulatory
- Sovereign Wealth Funds
- Sustainability
- Tax
- White Collar
website: https://www.dechert.com
---
