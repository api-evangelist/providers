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
  href: https://artifacts.apis.io/backpack-healthcare/security/backpack-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backpack-healthcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellobackpack.com/
- group: company
  title: ''
  type: About
  url: https://www.hellobackpack.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.hellobackpack.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hellobackpack.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.hellobackpack.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hellobackpack.com/insurance-fees
- group: company
  title: ''
  type: Careers
  url: https://www.hellobackpack.com/careers
- group: start
  title: ''
  type: Login
  url: https://www.carecompanion.hellobackpack.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellobackpack.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellobackpack.com/privacy-policy
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/backpack-care-companion/id6608968770
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.backpack.app
- group: commercial
  href: https://artifacts.apis.io/backpack-healthcare/terms/backpack-healthcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backpack-healthcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backpack-healthcare/privacy/backpack-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backpack-healthcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backpack-healthcare/eligibility/backpack-healthcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backpack-healthcare-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/backpack-healthcare/data-license/backpack-healthcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backpack-healthcare-data-license.yml
created: '2026-07-17'
description: Backpack Healthcare is a virtual (telehealth) pediatric and family mental health provider delivering therapy, psychiatry, and medication management for children, tweens, teens, young adults, and adults. It offers age-based care (Littles 4-10, Tweens & Teens 11-17, Young Adults 18+, and Adults) across concerns including ADHD, anxiety, autism spectrum disorder, depression, OCD, maternal mental health, and substance use, alongside a consumer Self Care / Care Companion mobile app. Backpack partners with health plans, schools, health systems, and community and government agencies to expand access to youth behavioral health, and is a Techstars portfolio company. It currently exposes no public developer API surface.
image: https://cdn.prod.website-files.com/69e3468d53775d6def2d8d26/6a46814929e14ecee3bc962f_Backpack%20Healthcare.png
layout: provider
modified: '2026-07-18'
name: Backpack Healthcare
nav: Providers
network: true
overview: 'Backpack Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Telehealth, and Pediatrics.


  Backpack Healthcare''s developer surface includes engineering blog, support, FAQ, pricing, and 13 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backpack-healthcare/backpack-healthcare-2026-07-25T202222.png
security:
- kind: domain-security
  name: Backpack Healthcare Domain Security
  slug: backpack-healthcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: backpack-healthcare
tags:
- Company
- Healthcare
- Mental Health
- Telehealth
- Pediatrics
- Behavioral Health
- Digital Health
- Therapy
- Psychiatry
- Virtual Therapy
- Pediatric Mental Health
- Insurance Covered
- Mental Health Services
website: https://www.hellobackpack.com/
---
