---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- group: commercial
  href: https://artifacts.apis.io/vitrue-health/plans/vitrue-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitrue-health-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vitrue-health/security/vitrue-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitrue-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitruehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vitruehealth.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vitruehealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://resources.vitruehealth.com/start-free-trial
- group: operate
  title: ''
  type: Support
  url: https://www.vitruehealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitruehealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitruehealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/vitrue-health/terms/vitrue-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vitrue-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vitrue-health/privacy/vitrue-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitrue-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vitrue-health/eligibility/vitrue-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vitrue-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vitrue-health/ai-preferences/vitrue-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vitrue-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vitrue-health/data-license/vitrue-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vitrue-health-data-license.yml
created: '2026-07-17'
description: Vitrue Health is a London-based, Techstars-backed digital health company providing an AI-powered musculoskeletal (MSK) and workplace ergonomics platform. Its VIDA product uses camera-based AI assessments to automate Display Screen Equipment (DSE) compliance, deliver personalized pain-management pathways, and give employers analytics through a VIDA Co-Pilot dashboard, reporting an average 34% reduction in MSK pain. The platform integrates with HR systems, learning management systems, and SSO/provisioning identity providers, but does not publish a public developer API, SDK, or API documentation.
image: https://cdn.prod.website-files.com/66b5c1672e8636170f8a895c/671679f7c1127d2b95259942_Vitrue%20Health.png
layout: provider
modified: '2026-07-21'
name: Vitrue Health
nav: Providers
network: true
overview: 'Vitrue Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Musculoskeletal, Ergonomics, and Workplace Wellness.


  Vitrue Health''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
plans:
- name: Vitrue Health Plans Pricing
  plan_count: 3
  slug: vitrue-health-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vitrue-health/vitrue-health-2026-09-02T170123.png
security:
- kind: domain-security
  name: Vitrue Health Domain Security
  slug: vitrue-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vitrue-health
tags:
- Company
- Digital Health
- Musculoskeletal
- Ergonomics
- Workplace Wellness
- DSE Compliance
- Occupational Health
- Artificial Intelligence
website: https://www.vitruehealth.com/
---
