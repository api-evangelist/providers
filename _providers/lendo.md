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
    error_semantics: documented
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Production API host backing the Lendo web and mobile applications. Discovered by probe at https://api.lendo.sa - it is live and returns a structured bilingual (Arabic/English) JSON envelope, but every
  name: Lendo Platform API
  slug: platform-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://lendo.sa
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lendo.sa/en/help-center
- group: docs
  title: ''
  type: Documentation
  url: https://www.lendo.sa/en/help-center
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lendo.sa/en/help-center
- group: operate
  title: ''
  type: Support
  url: https://lendo.freshdesk.com/en/support/tickets/new
- group: company
  title: ''
  type: Blog
  url: https://www.lendo.sa/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lendo.sa/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.lendo.sa/register
- group: start
  title: ''
  type: Login
  url: https://app.lendo.sa/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendo.sa/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendo.sa/en/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lendo.sa/
- group: auth
  href: https://artifacts.apis.io/lendo/security/lendo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lendo-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/lendo/llms/lendo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendo-llms.txt
- group: design
  href: https://artifacts.apis.io/lendo/conventions/lendo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lendo-conventions.yml
- group: design
  href: https://artifacts.apis.io/lendo/errors/lendo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lendo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lendo/conformance/lendo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lendo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lendo/security/lendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lendo/terms/lendo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lendo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lendo/privacy/lendo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lendo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lendo/eligibility/lendo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lendo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lendo/ai-preferences/lendo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lendo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lendo/data-license/lendo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lendo-data-license.yml
created: '2026-07-17'
description: Lendo (شركة ليندو السعودية للتمويل) is a Riyadh-based Saudi fintech licensed by the Saudi Central Bank (SAMA, License No. 61/A SH/202203, capital SAR 50M) that operates the Kingdom's first SAMA-licensed Sharia-compliant debt-based crowdfunding platform. Lendo connects small and medium enterprises needing liquidity with retail and institutional investors, offering invoice financing, working capital financing, purchase-order financing and term loans funded within 48 hours of document completion, alongside government-backed programs with Monshaat, SME Bank, the Tourism Development Fund, the Cultural Development Fund, Modon and the Kafala guarantee scheme. On the investor side it runs tiered retail products (Basic, Premium, High Net Worth), an auto-invest engine and an A-D credit scoring engine, reporting SAR 4.5B+ in cumulative financing across 10,000+ funded deals at a 2.93% overall default rate. Lendo publishes no public developer program, API documentation or SDKs; its production
  API host is authentication-gated and its machine-readable public surface is limited to an llms.txt and a SafeBase-hosted trust center.
image: https://cdn.prod.website-files.com/694bacb635847d327e4bb887/6976655d086075b08122ba96_OG%20Image.png
layout: provider
modified: '2026-07-19'
name: Lendo
nav: Providers
network: true
overview: 'Lendo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Crowdfunding.


  Lendo''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.95
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 28.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lendo/lendo-2026-07-25T224908.png
security:
- kind: domain-security
  name: Lendo Domain Security
  slug: lendo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lendo Trust Center
  slug: lendo-trust-center
  summary_line: SAMA CSF
slug: lendo
tags:
- Company
- Financial Services
- Fintech
- Lending
- Crowdfunding
- Invoice Financing
- SME Finance
- Islamic Finance
- Saudi Arabia
- Middle East
website: https://lendo.sa
---
