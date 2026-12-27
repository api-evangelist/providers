---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://sword.com/business/health-plans
- group: commercial
  href: https://artifacts.apis.io/sword/plans/sword-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sword-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://swordhealth.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://swordhealth.com/faq
- group: start
  title: ''
  type: Login
  url: https://client-portal.us.swordhealth.com/
- group: company
  title: ''
  type: Website
  url: https://swordhealth.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.swordhealth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SWORDHealth
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.swordhealth.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.swordhealth.com/
- group: auth
  title: ''
  type: Security
  url: https://swordhealth.com/security/responsible-disclosure
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://swordhealth.com/security/responsible-disclosure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swordhealth.com/legal/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swordhealth.com/legal/terms-and-conditions
- group: design
  href: https://artifacts.apis.io/sword/lifecycle/sword-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sword-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sword/security/sword-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/sword-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sword/security/sword-vulnerability-disclosure.yml
  title: Vulnerability disclosure artifact
  type: VulnerabilityDisclosure
  url: security/sword-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sword/security/sword-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sword-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sword/terms/sword-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sword-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sword/privacy/sword-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sword-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sword/eligibility/sword-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sword-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sword/ai-preferences/sword-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sword-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sword/data-license/sword-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sword-data-license.yml
created: '2026-07-17'
description: Sword Health is a digital health company delivering AI-powered virtual care for musculoskeletal (MSK) pain, pelvic health, and injury prevention. Founded in 2015 in Portugal by Virgilio Bento, Sword pairs licensed physical therapists with motion-sensor and computer-vision technology so members can complete clinically supervised physical therapy from home. Its platform spans an enrollment platform, a treatment platform, a mobile application backed by a mobile API, a file-exchange platform for enterprise clients, and an AI care system. Sword serves 1,000+ enterprise and health-plan clients across three continents, is backed by investors including General Catalyst, Khosla Ventures, Founders Fund, and Transformation Capital, and maintains SOC 2 Type 2, HITRUST, ISO 13485, HIPAA, GDPR, and Cyber Essentials compliance. Sword does not currently publish a public developer API program; this profile captures its identity, status, security, and compliance surface.
image: https://swordhealth.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Sword
nav: Providers
network: true
overview: 'Sword is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Physical Therapy, and Musculoskeletal.


  Sword''s developer surface includes pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Sword Plans Pricing
  plan_count: 0
  slug: sword-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 12.1
      score: 14.4
      weight: 0.15
    base: 18.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sword/sword-2026-10-11T192940.png
security:
- kind: domain-security
  name: Sword Domain Security
  slug: sword-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sword Vulnerability Disclosure
  slug: sword-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Sword Trust Center
  slug: sword-trust-center
  summary_line: SOC 2 Type 2, HITRUST, ISO 13485:2016, HIPAA, HITECH, GDPR, Cyber Essentials, PIPEDA
slug: sword
tags:
- Company
- Digital Health
- Healthcare
- Physical Therapy
- Musculoskeletal
- Telehealth
- Artificial Intelligence
- Remote Patient Monitoring
website: https://swordhealth.com/
---
