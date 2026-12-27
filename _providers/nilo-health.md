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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nilo-health/security/nilo-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nilo-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nilohealth.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://nilohealth.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://nilohealth.com/resources/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nilohealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.nilohealth.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.nilohealth.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@nilohealth.com
- group: auth
  href: https://artifacts.apis.io/nilo-health/security/nilo-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nilo-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://nilohealth.com/trust/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nilo-health
- group: commercial
  href: https://artifacts.apis.io/nilo-health/terms/nilo-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nilo-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nilo-health/privacy/nilo-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nilo-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nilo-health/compliance/nilo-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nilo-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/nilo-health/eligibility/nilo-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nilo-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nilo-health/ai-preferences/nilo-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nilo-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nilo-health/data-license/nilo-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nilo-health-data-license.yml
created: '2026-07-17'
description: Nilo Health (nilo.health) is a Berlin-based employee mental health platform that helps businesses support their workforce's mental well-being. Founded in 2019 by Ines Raeth, Catalina Turlea and Jonas Keil, nilo gives teams access to 500+ psychologists for 1:1 video counseling in 50+ languages, alongside self-guided digital programs, group roundtables, and an HR analytics dashboard. It is delivered to employers as a company benefit (SaaS) rather than through a public developer API; there is no published developer portal, API reference, SDKs, or OpenAPI at this time. nilo integrates with HR platforms such as Personio and Lano via partner marketplaces, and publishes a trust center citing ISO/IEC 27001. The company is backed by Speedinvest and was added to the API Evangelist network as a Speedinvest portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nilo-health.png
layout: provider
modified: '2026-07-20'
name: Nilo Health
nav: Providers
network: true
overview: 'Nilo Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Health, Human Resources, and Employee Benefits.


  Nilo Health''s developer surface includes pricing, engineering blog, support, and 14 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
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
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nilo-health/nilo-health-2026-08-07T185301.png
security:
- kind: domain-security
  name: Nilo Health Domain Security
  slug: nilo-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Nilo Health Trust Center
  slug: nilo-health-trust-center
  summary_line: ISO/IEC 27001
slug: nilo-health
tags:
- Company
- Mental Health
- Health
- Human Resources
- Employee Benefits
- Wellbeing
- Telehealth
- Software-as-a-Service
website: https://nilohealth.com/
---
