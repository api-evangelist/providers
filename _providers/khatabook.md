---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/khatabook/security/khatabook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khatabook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://khatabook.com
- group: company
  title: ''
  type: About
  url: https://khatabook.com/about
- group: company
  title: ''
  type: Blog
  url: https://khatabook.com/blog/
- group: other
  title: ''
  type: Cashbook
  url: https://cashbook.in
- group: other
  title: ''
  type: BizAnalyst
  url: https://www.bizanalyst.in
- group: other
  title: ''
  type: Pagarkhata
  url: https://khatabook.com/pagarkhata
- group: other
  title: ''
  type: Calculators
  url: https://khatabook.com/calculators
- group: other
  title: ''
  type: GstCalculator
  url: https://khatabook.com/calculators/gst-calculator
- group: build
  title: ''
  type: HsnCodeFinder
  url: https://khatabook.com/hsn-code-finder
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.khatabook.cashbook
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/in/app/khatabook-credit-ledger-book/id6633420817
- group: build
  title: ''
  type: GitHub
  url: https://github.com/khatabook
- group: company
  title: ''
  type: Careers
  url: https://khatabook.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://khatabook.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://khatabook.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://khatabook.com/terms-and-conditions
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/khatabookapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/khatabook
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/khatabookapp
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KhatabookOfficial
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/khatabookofficial
created: '2026-05-24'
description: Khatabook is a Bengaluru, India-based fintech company building a mobile-first digital ledger ("bahi khata") and business management platform for India's 6.3 crore-strong MSME sector. Founded in 2018 by Ravish Naresh, Vaibhav Kalpe, Dhanesh Kumar, and Jaideep Poonia, its flagship Khatabook Android app lets shopkeepers and small merchants record credit transactions ("udhaar"), send free WhatsApp/SMS payment reminders, collect payments via UPI and QR codes, and generate ledger statements — replacing the paper notebook ("khata") historically used across Indian retail. The app has been downloaded over 50 million times and is offered in 13+ Indian languages. Khatabook's portfolio also includes Cashbook (cash-in/cash-out tracking), Pagarkhata/Pagarbook (staff attendance and salary management), Biz Analyst (Tally mobility for accountants, acquired in 2021 for ~$10M), and a suite of GST, EMI, income tax, payroll, and loan calculators. The company has raised roughly $190M across seed
  through Series C from Sequoia Capital, Tencent, DST Global, GGV Capital, Y Combinator, B Capital, Moore Strategic Ventures, and angels including MS Dhoni, valuing it around $600M. Khatabook monetizes via SMB lending tie-ups, premium business tools, and adjacent fintech distribution. The Khatabook GitHub organization (verified, owns khatabook.com) exists but has no public repositories, and the company does not publish a public developer API, SDK, OpenAPI spec, or partner program — its surface is a consumer/SMB mobile app rather than a developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/khatabook.png
layout: provider
modified: '2026-05-24'
name: Khatabook
nav: Providers
network: true
overview: 'Khatabook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Digital Ledger, Bahi Khata, Bookkeeping, and Accounting.


  Khatabook''s developer surface includes engineering blog, GitHub presence, YouTube channel, and 19 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 19.5
      score: 10.8
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/khatabook/khatabook-2026-06-20T184024.png
security:
- kind: domain-security
  name: Khatabook Domain Security
  slug: khatabook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: khatabook
tags:
- Fintech
- Digital Ledger
- Bahi Khata
- Bookkeeping
- Accounting
- MSME
- Small Business
- India
- UPI
- QR Payments
- Payment Reminders
- Cash Book
- Pagarbook
- Biz Analyst
- Tally Mobility
- Staff Management
- GST
- Calculators
- Consumer App
website: https://khatabook.com
---
