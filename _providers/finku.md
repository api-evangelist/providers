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
  type: Website
  url: https://finku.id
- group: company
  title: ''
  type: Blog
  url: https://finku.id/id/blog
- group: operate
  title: ''
  type: Support
  url: https://finku.id/id/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finku.id/id/terms-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finku.id/id/terms-and-privacy
- group: auth
  href: https://artifacts.apis.io/finku/security/finku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finku-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/finku/terms/finku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finku-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finku/privacy/finku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finku-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finku/eligibility/finku-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finku-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finku/ai-preferences/finku-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finku-ai-preferences.yml
created: '2026-07-17'
description: Finku is an AI-based personal finance management (PFM) mobile app from Indonesia, recognized as the number-one Indonesia PFM app and a Google Play "Best of 2025" selection with more than one million users. It helps people track expenses, set budgets, and build better money habits through manual entry, receipt and bank e-statement scanning, and FinGPT, a chat-based AI financial assistant. The app connects multiple banks and e-wallets, generates real-time interactive dashboards and reports, and runs a freemium model with a Premium tier. Finku is registered with Indonesian regulators OJK, Kominfo, AFTECH, and AFPI, and secures user data with 256-bit AES encryption. Finku is a consumer application and does not currently publish a public developer API, SDK, or developer portal; this profile originated as a VC-portfolio lead for the API Evangelist network.
image: https://finku.id/_next/static/media/finku-logo-white.2bdd6e55.png
layout: provider
modified: '2026-07-19'
name: Finku
nav: Providers
network: true
overview: 'Finku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Fintech, Budgeting, and Expense Tracking.


  Finku''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finku/finku-2026-07-25T214529.png
security:
- kind: domain-security
  name: Finku Domain Security
  slug: finku-domain-security
  summary_line: TLSv1.3 · DMARC
slug: finku
tags:
- Company
- Personal Finance
- Fintech
- Budgeting
- Expense Tracking
- Money Management
- Financial Analytics
- AI Assistant
- Indonesia
- Consumer
website: https://finku.id
---
