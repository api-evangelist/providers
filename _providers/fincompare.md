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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://fincompare.de/feed
- group: auth
  href: https://artifacts.apis.io/fincompare/security/fincompare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincompare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fincompare.de/
- group: start
  title: ''
  type: SignUp
  url: https://anfrage.fincompare.de
- group: start
  title: ''
  type: Login
  url: https://app.fincompare.de/account/login
- group: operate
  title: ''
  type: Support
  url: https://fincompare.de/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fincompare.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fincompare.de/datenschutz
- group: commercial
  href: https://artifacts.apis.io/fincompare/terms/fincompare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fincompare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fincompare/privacy/fincompare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fincompare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fincompare/eligibility/fincompare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fincompare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fincompare/ai-preferences/fincompare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fincompare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fincompare/data-license/fincompare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fincompare-data-license.yml
created: '2026-07-17'
description: Fincompare (now operating under the Fynbiz brand alongside Compeon) is a Berlin-based digital financing marketplace for small and medium-sized enterprises. Founded in 2017, the platform lets businesses request, compare, and close financing offers from 100+ banks and alternative lenders in one place, covering business loans, leasing, factoring, goods and warehouse financing, real-estate financing, and revenue-based financing. Fincompare connects lenders such as ING, VR Smart Finanz, and iwoca directly through bank API integrations to automate credit decisions. The company was acquired by a consortium of DZ Bank, several Volksbanken, and Atruvia in 2021. Fincompare operates a customer-facing SME financing product; it does not publish a public developer API or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fincompare.png
layout: provider
modified: '2026-10-06'
name: Fincompare
nav: Providers
network: true
overview: 'Fincompare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financing, SME Lending, Fintech, and Loans.


  Fincompare''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.47
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fincompare/fincompare-2026-07-25T214508.png
security:
- kind: domain-security
  name: Fincompare Domain Security
  slug: fincompare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fincompare
tags:
- Company
- Financing
- SME Lending
- Fintech
- Loans
- Comparison Marketplace
- Banking
- Factoring
- Leasing
- Germany
website: https://fincompare.de/
---
