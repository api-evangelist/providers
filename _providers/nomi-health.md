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
  href: https://artifacts.apis.io/nomi-health/security/nomi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nomi-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nomi-health/llms/nomi-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nomi-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.nomihealth.com/
- group: company
  title: ''
  type: About
  url: https://www.nomihealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.nomihealth.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.nomihealth.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.nomihealth.com/careers
- group: operate
  title: ''
  type: Support
  url: https://www.nomihealth.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.nomihealth.com/pc/join-the-network
- group: start
  title: ''
  type: Login
  url: https://app.nomihealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nomihealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nomihealth.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.nomihealth.com/security-controls
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nomi-health/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nomihealth
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Nomi-Health-106470774923973/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/nomihealth/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/nomi-health_stock/
- group: commercial
  href: https://artifacts.apis.io/nomi-health/terms/nomi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nomi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nomi-health/privacy/nomi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nomi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nomi-health/eligibility/nomi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nomi-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nomi-health/ai-preferences/nomi-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nomi-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nomi-health/data-license/nomi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nomi-health-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: Nomi Health ships its payments, claims and analytics platform only through authenticated tenant portals — app.nomihealth.com and provider.nomihealth.com are single-page apps that answer 200 with the same HTML shell for /openapi.json, /swagger.json and every /.well-known/ path — while developer., developers., docs. and api.nomihealth.com do not resolve in DNS, the published sitemap lists no developer or integration page, and the nomihealth GitHub account has zero public repositories.
  evidence:
  - status: 200
    url: https://www.nomihealth.com/sitemap.xml
  - status: 404
    url: https://www.nomihealth.com/llms.txt
  - status: 404
    url: https://www.nomihealth.com/.well-known/security.txt
  - status: 200
    url: https://app.nomihealth.com/openapi.json
  - status: 200
    url: https://api.github.com/users/nomihealth/repos
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: Nomi Health is a Utah-based direct healthcare and healthcare fintech company founded in 2019 that operates a payments, claims and analytics platform for self-funded employers, health plans, brokers and providers. Its stack spans real-time provider payments and claims adjudication (Healthcare Financial Services), directly contracted provider networks (Direct Network / Open Network), benefits-data analytics through Artemis by Nomi Health, and direct patient care services. Nomi Health operates authenticated web portals for providers, members and employers, but publishes no public developer program, API reference, or machine-readable specification.
image: https://cdn.prod.website-files.com/6536dc5e6afea703703d0814/6536e93a7fa28173391ba2ab_App%201%202.jpg
layout: provider
modified: '2026-08-04'
name: Nomi Health
nav: Providers
network: true
overview: 'Nomi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Payments, and Financial Services.


  Nomi Health''s developer surface includes engineering blog, support, signup flow, and 20 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nomi-health/nomi-health-2026-08-07T185444.png
security:
- kind: domain-security
  name: Nomi Health Domain Security
  slug: nomi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nomi-health
tags:
- Company
- Health
- Healthcare
- Payments
- Financial Services
- Insurance
- Benefits
- Analytics
- Claims
website: https://www.nomihealth.com/
---
