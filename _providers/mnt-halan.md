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
  href: https://artifacts.apis.io/mnt-halan/security/mnt-halan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnt-halan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnt-halan.com
- group: other
  title: ''
  type: ConsumerApp
  url: https://halan.com
- group: company
  title: ''
  type: About
  url: https://halan.com/about/
- group: other
  title: ''
  type: Services
  url: https://mnt-halan.com/#services
- group: company
  title: ''
  type: Investors
  url: https://mnt-halan.com/#investors
- group: company
  title: ''
  type: News
  url: https://mnt-halan.com/#news
- group: company
  title: ''
  type: ConsumerNews
  url: https://halan.com/news/
- group: other
  title: ''
  type: HalanLife
  url: https://halan.com/halan-life/
- group: operate
  title: ''
  type: Contact
  url: https://halan.com/contact-us-2/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/eg/app/halan/id1490416042
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.halan.halan
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/mnt_halan
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mnt-halan
- group: company
  title: ''
  type: Blog
  url: https://mnt-halan.com/feed
created: '2026-05-24'
description: MNT-Halan is a Cairo, Egypt-headquartered fintech holding company and Egypt's first private fintech unicorn, founded in 2017 by Mounir Nakhla (CEO) and Ahmed Mohsen (CTO). MNT-Halan operates a financial super app ("Halan") and a vertically integrated digital ecosystem covering micro-finance and SME lending, consumer credit, e-payments and money transfers, an e-wallet, prepaid and installment cards, payroll advances, investment and gold-installment products, and e-commerce (electronics, appliances, FMCG, e-grocer). Lending products span nano loans up to EGP 2,000, microloans, consumer loans up to EGP 500,000 over 36 installments, SME loans from EGP 200,000 up to EGP 15 million, education and home financing up to EGP 4 million, light-vehicle financing, and buy-now-pay-later. The Halan app and its supporting agent network reportedly serve 5–7 million customers, have disbursed in excess of USD 4 billion in loans across 3 million borrowers, and process 100+ million USD in monthly
  payments and 50+ million USD in monthly e-commerce sales. After raising USD 400 million in 2023 to cross unicorn status and an additional USD 157.5 million in 2024 (including an IFC investment), MNT-Halan expanded beyond Egypt into Turkey (via the August 2024 acquisition of Tam Finans), the UAE (December 2024 launch), and Pakistan. MNT-Halan's revenue model is interest and fees on lending, merchant and payment fees, e-commerce gross margin, and card interchange; the company markets directly to consumers and SMEs through its Halan app and physical outlets, and does not publish a public developer API, SDK, partner sandbox, or open-source code repository.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mnt-halan.png
layout: provider
modified: '2026-05-24'
name: MNT-Halan
nav: Providers
network: true
overview: 'MNT-Halan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Fintech, Microfinance, Consumer Lending, and SME Lending.


  MNT-Halan''s developer surface includes product news, engineering blog, and 13 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 5.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.6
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
    discoverability: 49.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - pakistan
    - turkey
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - india-south-asia
    - mena
    - middle-east
    - north-africa
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mnt-halan/mnt-halan-2026-06-20T185648.png
security:
- kind: domain-security
  name: MNT-Halan Domain Security
  slug: mnt-halan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mnt-halan
tags:
- Financial Services
- Fintech
- Microfinance
- Consumer Lending
- SME Lending
- Digital Payments
- Digital Wallet
- Mobile Wallet
- Prepaid Cards
- Installment Cards
- Buy Now Pay Later
- Payroll Advance
- Savings
- Investment
- E-Commerce
- Super App
- Financial Inclusion
- Unbanked
- Egypt
- MENA
- Turkey
- United Arab Emirates
- Pakistan
website: https://mnt-halan.com
---
