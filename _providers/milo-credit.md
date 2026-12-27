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
  href: https://artifacts.apis.io/milo-credit/security/milo-credit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milo-credit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.milo.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.milo.io/accounts/#/welcome
- group: start
  title: ''
  type: Login
  url: https://app.milo.io/accounts/#/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.milo.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.milo.io/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.milo.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.milo.io/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.milo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.milo.io/api
- group: commercial
  href: https://artifacts.apis.io/milo-credit/terms/milo-credit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/milo-credit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/milo-credit/privacy/milo-credit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/milo-credit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/milo-credit/compliance/milo-credit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/milo-credit-compliance.yml
- group: other
  href: https://artifacts.apis.io/milo-credit/eligibility/milo-credit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/milo-credit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/milo-credit/ai-preferences/milo-credit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/milo-credit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/milo-credit/data-license/milo-credit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/milo-credit-data-license.yml
created: '2026-07-17'
description: Milo (formerly Milo Credit) is a Miami-based financial technology company and licensed mortgage lender that pioneered crypto-backed lending. Milo lets cryptocurrency holders access cash or finance U.S. real estate without selling their digital assets, offering crypto-backed mortgages with up to 100% financing, self-custody mortgages, and crypto-backed loans funded in as little as 24 hours, with rates starting around 7%. The company was an early portfolio investment of QED Investors and operates as a consumer-facing lending platform rather than a developer/API-first company. As of this enrichment pass Milo publishes no public API, developer portal, SDKs, or API documentation; its public surface is a consumer web application (app.milo.io), a marketing site, a blog, an FAQ, and a hosted trust/security center. This profile is maintained in the API Evangelist network as a company record.
image: https://www.milo.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Milo Credit
nav: Providers
network: true
overview: 'Milo Credit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Mortgage, and Cryptocurrency.


  Milo Credit''s developer surface includes signup flow, engineering blog, support, API reference, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/milo-credit/milo-credit-2026-08-07T172917.png
security:
- kind: domain-security
  name: Milo Credit Domain Security
  slug: milo-credit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: milo-credit
tags:
- Company
- Fintech
- Lending
- Mortgage
- Cryptocurrency
- Crypto-Backed Loans
- Real Estate
- Consumer Finance
website: https://www.milo.io/
---
