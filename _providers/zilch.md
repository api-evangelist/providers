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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.zilch.com/uk/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.zilch.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.zilch.com/uk/thegreen/
- group: company
  title: ''
  type: News
  url: https://www.zilch.com/corporate/news/
- group: other
  title: ''
  type: Merchants
  url: https://www.zilch.com/uk/retailers/
- group: start
  title: ''
  type: SignUp
  url: https://customers.payzilch.com/apply/
- group: start
  title: ''
  type: Login
  url: https://customers.payzilch.com/login/
- group: auth
  title: ''
  type: Compliance
  url: https://www.zilch.com/uk/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zilch.com/uk/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zilch.com/uk/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/zilch/well-known/zilch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zilch-security.txt
- group: agent
  href: https://artifacts.apis.io/zilch/well-known/zilch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zilch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zilch/security/zilch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zilch-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zilch.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/zilch/security/zilch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zilch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zilch/llms/zilch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zilch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zilch/terms/zilch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zilch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zilch/privacy/zilch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zilch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zilch/compliance/zilch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zilch-compliance.yml
- group: other
  href: https://artifacts.apis.io/zilch/eligibility/zilch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zilch-eligibility.yml
created: '2026-07-24'
description: 'Zilch is a London-headquartered "buy now, pay later" and ad-subsidised payments network founded in 2018, and one of the United Kingdom''s most prominent BNPL brands. Rather than integrating at each retailer''s checkout, Zilch is deliberately merchant-agnostic: consumers apply in the Zilch mobile app, receive a virtual (and physical) Mastercard, and can Pay-in-3, pay over six weeks, or Pay-now-and-earn-cashback anywhere Mastercard is accepted, online or in-store, through Apple Pay and Google Pay wallets. Because Zilch reaches merchants over the open Mastercard card rails and relies on partners such as Mastercard for card issuing and Checkout.com as its payments processor, it does not operate a public merchant-integration or developer platform the way a PSP or open-banking provider does. As of this review Zilch publishes no developer portal, no API reference, and no downloadable OpenAPI/Swagger specification; its public surface is a consumer marketing site, a help centre, and
  a customer sign-up/login app. This profile therefore records Zilch''s verified public web properties honestly and carries no API entries, because none are publicly documented.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Zilch
nav: Providers
network: true
overview: 'Zilch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, United Kingdom, Buy Now Pay Later, Consumer Credit, and Digital Wallet.


  Zilch''s developer surface includes engineering blog, product news, signup flow, and 17 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zilch/zilch-2026-09-02T171739.png
security:
- kind: domain-security
  name: Zilch Domain Security
  slug: zilch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zilch Vulnerability Disclosure
  slug: zilch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zilch
tags:
- Payments
- United Kingdom
- Buy Now Pay Later
- Consumer Credit
- Digital Wallet
- Cards
- Mastercard
- Fintech
website: https://www.zilch.com/uk/
---
