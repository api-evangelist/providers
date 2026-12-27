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
  type: BlogRSS
  url: https://peppy.health/blogs/rss.xml
- group: company
  title: ''
  type: Website
  url: https://peppy.health
- group: company
  title: ''
  type: Blog
  url: https://peppy.health/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peppy.health/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peppy.health/end-user-licence-agreement-2026
- group: operate
  title: ''
  type: Support
  url: https://peppy.health/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: https://peppy.health
- group: design
  href: https://artifacts.apis.io/peppy/conformance/peppy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peppy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/peppy/security/peppy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peppy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/peppy/terms/peppy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peppy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peppy/privacy/peppy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peppy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peppy/compliance/peppy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/peppy-compliance.yml
- group: other
  href: https://artifacts.apis.io/peppy/eligibility/peppy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peppy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peppy/ai-preferences/peppy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peppy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peppy/data-license/peppy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peppy-data-license.yml
created: '2026-07-17'
description: Peppy is a global employee healthcare benefits platform, delivered through a mobile app, that connects workers with specialist clinicians across key life stages. Offered by employers as a benefit, Peppy provides unlimited access to practitioners covering women's health, men's health, fertility, pregnancy and early parenthood, menopause, and neurodiversity, alongside lifestyle support for nutrition, fitness, and mental wellbeing. Peppy operates a consumer and employer facing service and does not publish a public developer API; this profile captures its published web properties and security posture. Peppy is a Seedcamp portfolio company.
image: https://peppy.health/hubfs/peppy-logo.png
layout: provider
modified: '2026-10-06'
name: Peppy
nav: Providers
network: true
overview: 'Peppy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Employee Benefits, and Digital Health.


  Peppy''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peppy/peppy-2026-09-02T151027.png
security:
- kind: domain-security
  name: Peppy Domain Security
  slug: peppy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: peppy
tags:
- Company
- Health
- Healthcare
- Employee Benefits
- Digital Health
- Women's Health
- Menopause
- Fertility
- Neurodiversity
- Wellbeing
website: https://peppy.health
---
