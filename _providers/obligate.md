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
  url: https://www.obligate.com/press
- group: auth
  href: https://artifacts.apis.io/obligate/security/obligate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obligate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.obligate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obligate.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.obligate.com/obligate-for-investors/getting-started
- group: start
  title: ''
  type: Login
  url: https://app.obligate.com
- group: start
  title: ''
  type: SignUp
  url: https://app.obligate.com/auth?tab=signup
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.obligate.com/obligate-for-investors/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/63a02e47caead88db4be659f/6a465cc535b5fa553a28bf1c_240315_Obligate%20General%20Terms.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.prod.website-files.com/63a02e47caead88db4be659f/6a1804c228eb23cff2a9f1b2_Obligate%20Privacy%20Notice%20v3.0%20-%2020260601.pdf
- group: company
  title: ''
  type: Blog
  url: https://obligate.medium.com/
- group: agent
  href: https://artifacts.apis.io/obligate/llms/obligate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obligate-llms.txt
- group: commercial
  href: https://artifacts.apis.io/obligate/terms/obligate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/obligate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/obligate/privacy/obligate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/obligate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/obligate/eligibility/obligate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/obligate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/obligate/ai-preferences/obligate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/obligate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/obligate/data-license/obligate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/obligate-data-license.yml
created: '2026-07-17'
description: Obligate (formerly FQX) is a Swiss digital-securities infrastructure provider for regulated on-chain debt capital markets. Its AssetOS platform lets companies issue tokenized bonds and short-term notes as blockchain-based eNotes and eTrackers under the Swiss DLT Act and Code of Obligations, while institutional investors access regulated on-chain private credit, asset-backed securities and trade-finance yield products. Obligate automates the bond lifecycle with smart contracts across multiple blockchains, with built-in KYB/KYC, settlement and enforcement, reducing issuance cost and time versus traditional debt issuance.
image: https://cdn.prod.website-files.com/63a02e47caead88db4be659f/6a0c7575182806154dc15372_Screenshot%202026-05-19%20at%2016.36.06.png
layout: provider
modified: '2026-10-06'
name: Obligate
nav: Providers
network: true
overview: 'Obligate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Securities, Tokenization, Blockchain, and Debt Capital Markets.


  Obligate''s developer surface includes engineering blog, documentation, getting-started guide, signup flow, pricing, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 20.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/obligate/obligate-2026-08-07T185905.png
security:
- kind: domain-security
  name: Obligate Domain Security
  slug: obligate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: obligate
tags:
- Company
- Digital Securities
- Tokenization
- Blockchain
- Debt Capital Markets
- Private Credit
- Bonds
- Real World Assets
- Trade Finance
- Fintech
website: https://www.obligate.com
---
