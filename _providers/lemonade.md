---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A quick and easy way for partners to offer Lemonade homeowners, condo, and renters insurance to their users. Supports quoting, policy creation, and payment, either through the Maya bot drop-in or via '
  name: Lemonade Insurance API
  slug: lemonade-insurance-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lemonade/plans/lemonade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemonade-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lemonade/rate-limits/lemonade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lemonade-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lemonade/finops/lemonade-finops.yml
  title: ''
  type: FinOps
  url: finops/lemonade-finops.yml
- group: auth
  href: https://artifacts.apis.io/lemonade/security/lemonade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lemonade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lemonade/security/lemonade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemonade-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lemonade-inc-
- group: company
  title: ''
  type: Website
  url: https://www.lemonade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lemonade.com/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-doc-portal.lemonade.com/
- group: company
  title: ''
  type: Blog
  url: https://www.lemonade.com/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://www.lemonade.com/faq
- group: company
  title: ''
  type: Partners
  url: https://www.lemonade.com/partners-program
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lemonade.com/api-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lemonade.com/privacy-policy
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lemonade-hq
- group: agent
  title: ''
  type: LlmsText
  url: https://www.lemonade.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/lemonade/terms/lemonade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemonade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemonade/privacy/lemonade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemonade-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemonade/eligibility/lemonade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemonade-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lemonade/ai-preferences/lemonade-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lemonade-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lemonade/data-license/lemonade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lemonade-data-license.yml
created: '2024-07-02'
description: Lemonade, Inc. is an American insurance company. The company offers renters, homeowners, car, pet, and term life insurance in the United States, as well as contents and liability policies in Germany and the Netherlands and renters insurance in France. The Lemonade Insurance API allows partners to embed insurance quoting, policy creation, and payment flows for homeowners, condo, and renters policies into their own websites and apps.
finops:
- has_sources: false
  method: generated
  name: Lemonade Finops
  primary_unit: request
  service_category: API
  slug: lemonade-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lemonade.png
layout: provider
modified: '2026-04-28'
name: Lemonade
nav: Providers
network: true
overview: 'Lemonade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Renters Insurance, Home Insurance, Embedded Insurance, and Property and Casualty.


  Lemonade''s developer surface includes documentation, engineering blog, FAQ, GitHub presence, and 17 more developer resources.'
plans:
- name: Lemonade Plans Pricing
  plan_count: 3
  slug: lemonade-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Lemonade Rate Limits
  slug: lemonade-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 16.6
      score: 20.7
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.67
  coverage:
    artifact_dirs: 15
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemonade/lemonade-2026-06-20T184421.png
security:
- kind: domain-security
  name: Lemonade Domain Security
  slug: lemonade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lemonade Vulnerability Disclosure
  slug: lemonade-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lemonade
tags:
- Insurance
- Renters Insurance
- Home Insurance
- Embedded Insurance
- Property and Casualty
website: https://www.lemonade.com/
---
