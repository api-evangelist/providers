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
  url: https://www.noh.com.br/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.noh.com.br/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://noh.com.br/
- group: company
  title: ''
  type: Blog
  url: https://noh.com.br/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://noh.com.br/tarifas
- group: operate
  title: ''
  type: Support
  url: https://noh.com.br/meajuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noh.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noh.com.br/politica-de-privacidade
- group: auth
  href: https://artifacts.apis.io/noh/security/noh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noh-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/noh/terms/noh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noh/privacy/noh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noh/eligibility/noh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noh/ai-preferences/noh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noh/data-license/noh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noh-data-license.yml
created: '2026-07-17'
description: Noh is a Brazilian consumer fintech (neobank) founded in November 2021 by Ana Zucato and Octavio Turra, headquartered in Sao Paulo, SP. Noh pioneered Brazil's first joint account and shared card for couples, letting two partners manage money together with equal permissions, real-time expense visibility, automatic categorization, and a shared spending limit based on combined income. Products include a joint checking account, a shared Visa card (prepaid and credit), and payments via Pix, boleto, and card, plus joint investing. It is a consumer mobile app (iOS and Android) with no public developer API, developer portal, or documentation surface at this time. Backed by Kindred Ventures and other investors; added to the API Evangelist network as a portfolio-lead company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noh.png
layout: provider
modified: '2026-10-06'
name: Noh
nav: Providers
network: true
overview: 'Noh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Neobank, Payments, and Banking.


  Noh''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noh/noh-2026-08-07T185430.png
security:
- kind: domain-security
  name: Noh Domain Security
  slug: noh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: noh
tags:
- Company
- Fintech
- Neobank
- Payments
- Banking
- Consumer Finance
- Brazil
- Couples
website: https://noh.com.br/
---
