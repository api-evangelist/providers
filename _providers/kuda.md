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
  href: https://artifacts.apis.io/kuda/security/kuda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kuda.com
- group: other
  title: ''
  type: Personal
  url: https://kuda.com/en-ng/personal/
- group: other
  title: ''
  type: Business
  url: https://kuda.com/en-ng/business/
- group: docs
  title: ''
  type: OpenAPI
  url: https://kuda.com/en-ng/business/open-api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kuda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kudabank.gitbook.io/kudabank/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/kudabank
- group: company
  title: ''
  type: About
  url: https://kuda.com/about/
- group: company
  title: ''
  type: Careers
  url: https://kuda.com/careers/
- group: company
  title: ''
  type: Blog
  url: https://kuda.com/blog/
- group: company
  title: ''
  type: Press
  url: https://kuda.com/press/
- group: operate
  title: ''
  type: Help
  url: https://help.kuda.com
- group: auth
  title: ''
  type: Security
  url: https://kuda.com/security/
- group: operate
  title: ''
  type: Contact
  url: https://kuda.com/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://kuda.com/en-ng/legal/faq/openApi/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/joinkuda
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kudabank
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/joinkuda
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/joinkuda
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@joinkuda
created: '2026-05-24'
description: Kuda is a Nigerian digital-first retail bank — branded "the money app for Africans" and "the bank of the free" — founded in 2019 by Babs Ogundeyi and Musty Mustapha and headquartered in Lagos, Nigeria with operations in the United Kingdom. Kuda's Nigerian entity, Kuda Microfinance Bank, holds a national microfinance bank license from the Central Bank of Nigeria (CBN), and Kuda EMI Limited operates as an FCA-authorised electronic money institution in the UK. Kuda offers retail banking accounts with zero or low fees, debit cards, instant transfers, bill payments, savings ("Spend+Save"), investments, overdrafts, and personal loans through its iOS, Android, and web apps, plus a Business banking suite covering expense accounts and cards, payroll, invoicing, softPOS and physical POS terminals, business loans, and CAC business registration. Kuda also exposes an Open API ("Kuda Open API") aimed at fintechs, marketplaces, and businesses that want to embed Nigerian banking primitives
  — virtual accounts, name enquiry, intra- and inter-bank transfers, balance inquiry, transaction history, bill payments, and disbursements — directly into their own products, with sandbox and live environments, RSA-encrypted request payloads, and client libraries for Node.js, PHP, C#, Rust, and Kotlin hosted under the kudabank GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kuda.png
layout: provider
modified: '2026-05-24'
name: Kuda
nav: Providers
network: true
overview: 'Kuda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Neobank, Digital Bank, Consumer Banking, and Business Banking.


  Kuda''s developer surface includes documentation, GitHub presence, engineering blog, FAQ, YouTube channel, and 16 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.4
      score: 7.2
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuda/kuda-2026-06-20T184219.png
security:
- kind: domain-security
  name: Kuda Domain Security
  slug: kuda-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: kuda
tags:
- Banking
- Neobank
- Digital Bank
- Consumer Banking
- Business Banking
- Open Banking
- Payments
- Transfers
- Virtual Accounts
- Disbursements
- Bill Payments
- Savings
- Cards
- Point-of-Sale
- Lending
- Fintech
- Nigeria
- Africa
- CBN Licensed
- Microfinance Bank
website: https://kuda.com
---
