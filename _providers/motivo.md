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
  url: https://motivohealth.com/
- group: company
  title: ''
  type: About
  url: https://motivohealth.com/about
- group: operate
  title: ''
  type: Support
  url: https://motivohealth.com/help
- group: company
  title: ''
  type: Blog
  url: https://motivohealth.com/news
- group: start
  title: ''
  type: Login
  url: https://app.motivohealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motivohealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motivohealth.com/privacy
- group: auth
  href: https://artifacts.apis.io/motivo/security/motivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motivo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/motivo/terms/motivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motivo/privacy/motivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motivo/eligibility/motivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motivo-eligibility.yml
created: '2026-07-17'
description: Motivo is the leading managed clinical supervision platform for behavioral health organizations. It connects pre-licensed and post-graduate mental health professionals with 1,500+ vetted clinical supervisors across all 50 states, enabling organizations to expand their workforce, reduce burnout, and meet licensure requirements. The fully-managed platform handles supervisor vetting, compliance and documentation, scheduling, HIPAA-compliant video sessions, and payment processing, and includes group supervision, peer consultation, webinars, and workforce-development resources. Motivo serves behavioral health centers, treatment facilities, health plans, and digital health companies. As of this profile Motivo publishes no public developer API, SDK, or developer portal; its platform is delivered as a managed SaaS product and it consumes third-party APIs (e.g. Google Calendar) internally.
image: https://motivo-marketing.imgix.net/static/og-default.jpg
layout: provider
modified: '2026-07-20'
name: Motivo
nav: Providers
network: true
overview: 'Motivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Behavioral Health, Mental Health, Clinical Supervision, and Healthcare Workforce.


  Motivo''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motivo/motivo-2026-08-07T184333.png
security:
- kind: domain-security
  name: Motivo Domain Security
  slug: motivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motivo
tags:
- Company
- Behavioral Health
- Mental Health
- Clinical Supervision
- Healthcare Workforce
- Telehealth
- HIPAA
- Software-as-a-Service
website: https://motivohealth.com/
---
