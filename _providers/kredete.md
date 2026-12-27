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
  url: https://www.kredete.io/
- group: company
  title: ''
  type: Blog
  url: https://www.kredete.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.kredete.io/faq/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kredete.io/kredete-plus/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kredete.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kredete.io/legal/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.kredete.io/legal/licenses/
- group: company
  title: ''
  type: About
  url: https://www.kredete.io/about/
- group: operate
  title: ''
  type: Contact
  url: https://www.kredete.io/contact/
- group: auth
  href: https://artifacts.apis.io/kredete/security/kredete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kredete-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kredete/llms/kredete-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kredete-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kredete/terms/kredete-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kredete-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kredete/privacy/kredete-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kredete-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kredete/eligibility/kredete-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kredete-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kredete/ai-preferences/kredete-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kredete-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kredete/data-license/kredete-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kredete-data-license.yml
created: '2026-07-17'
description: Kredete is an intelligent global finance app for diaspora and emerging-market communities, founded in 2022 and operating across four continents. It moves money across 60+ markets at the mid-market rate with settlement in about ten seconds, issues US dollar Visa cards accepted in 170+ countries, opens multi-currency accounts in the customer's own name, pays yield on US dollar savings held through partner US chartered institutions, and reports rent and repayment history to the major US credit bureaus so customers build a US credit file. Kredete for Business adds multi-currency operating accounts, corporate cards, FedWire routing, payroll, and invoicing. An in-app agent runs these actions on the customer's behalf with confirmation. Kredete is a financial technology company, not a bank; remittance and banking services are provided by partner US licensed financial institutions. Backed by Partech and Techstars. As of this enrichment pass Kredete publishes no public developer API,
  developer portal, SDK, or machine-readable API description.
image: https://kredete.io/og-image.png
layout: provider
modified: '2026-07-19'
name: Kredete
nav: Providers
network: true
overview: 'Kredete is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Payments, Remittances, and Cross-Border Payments.


  Kredete''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kredete/kredete-2026-07-25T224254.png
security:
- kind: domain-security
  name: Kredete Domain Security
  slug: kredete-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kredete
tags:
- Company
- Financial Services
- Payments
- Remittances
- Cross-Border Payments
- Banking
- Credit
- Cards
- Savings
- Fintech
- Emerging Markets
- Africa
website: https://www.kredete.io/
---
