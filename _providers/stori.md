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
- group: company
  title: ''
  type: Blog
  url: https://www.storicard.com/blog
- group: auth
  href: https://artifacts.apis.io/stori/security/stori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stori-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storicard.com/
- group: company
  title: ''
  type: WebsiteEnglish
  url: https://www.storicard.com/en
- group: company
  title: ''
  type: AboutUs
  url: https://www.storicard.com/en/about-us
- group: other
  title: ''
  type: WeAreStori
  url: https://www.storicard.com/en/we-are-stori
- group: company
  title: ''
  type: Careers
  url: https://www.storicard.com/en/talent
- group: other
  title: ''
  type: StoriCard
  url: https://www.storicard.com/mx/tarjeta-de-credito-stori
- group: other
  title: ''
  type: StoriBlack
  url: https://www.storicard.com/mx/stori-black
- group: other
  title: ''
  type: CuentaPlus
  url: https://www.storicard.com/mx/cuenta
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=ai.powerup.stori
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/mx/app/stori-cr%C3%A9dito-y-ahorro/id1494984791
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stori-card
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/powerup-technology
created: '2026-05-24'
description: Stori is a Mexico City–headquartered fintech (operating as a regulated Sociedad Financiera Popular under CNBV and CONDUSEF oversight) on a mission to democratize credit access for the roughly 400 million underbanked consumers in Latin America. Founded in 2019, the company achieved unicorn status in 2022 and has raised over $400M from investors including GGV Capital, General Catalyst, Lightspeed Venture Partners, Goodwater Capital, Source Code Capital, Vision Plus Capital, BAI Capital, Tresalia, and GIC. Stori's flagship product is the Stori Card, an inclusive Visa credit card marketed to first-time borrowers with little or no formal credit history, alongside Stori Black (premium tier), co-branded cards (SHEIN, Farmacias Similares, sports teams), Cuenta+ (a commission-free deposit account advertising up to 15% annual returns), personal loans up to roughly $3,000 MXN-equivalent, and payment services covering bill pay, mobile recharges, and phone-based merchant collection. The
  platform is delivered exclusively through its iOS and Android mobile apps and serves more than five million Mexican users. Stori has no public developer API, SDK, CLI, webhook surface, or open-source release; its revenue model is interest, interchange, and fee income from consumer credit and deposit products, with operations in Mexico, Colombia, and a U.S. corporate presence in Arlington, Virginia.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stori.png
layout: provider
modified: '2026-10-06'
name: Stori
nav: Providers
network: true
overview: 'Stori is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Neobank, Digital Bank, Consumer Finance, and Credit Cards.


  Stori''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.21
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stori/stori-2026-06-20T194603.png
security:
- kind: domain-security
  name: Stori Domain Security
  slug: stori-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stori
tags:
- Financial Services
- Neobank
- Digital Bank
- Consumer Finance
- Credit Cards
- Financial Inclusion
- Underbanked
- Personal Loans
- Deposit Accounts
- Savings
- Bill Pay
- Mobile Banking
- Fintech
- Latin America
- Mexico
website: https://www.storicard.com/
---
