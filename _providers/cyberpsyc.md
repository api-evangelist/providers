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
  href: https://artifacts.apis.io/cyberpsyc/security/cyberpsyc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyberpsyc-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://welltrack.com/compliance/
- group: auth
  href: https://artifacts.apis.io/cyberpsyc/security/cyberpsyc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberpsyc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welltrack.com
- group: operate
  title: ''
  type: Support
  url: https://welltrack.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://welltrack.com/resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://welltrack.com/boost/
- group: start
  title: ''
  type: Login
  url: https://app.welltrack.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.welltrack-boost.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.welltrack-boost.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cyberpsyc/terms/cyberpsyc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cyberpsyc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cyberpsyc/eligibility/cyberpsyc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cyberpsyc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cyberpsyc/data-license/cyberpsyc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cyberpsyc-data-license.yml
created: '2026-07-17'
description: CyberPsyc Software Solutions, operating as WellTrack Boost (now part of ProtoCall Services), builds self-guided, clinically-supported digital cognitive behavioral therapy (CBT) tools for behavioral health and wellness. The platform lets users assess and understand their mental health on their own devices and schedule through MoodCheck mood tracking, the Zen Room, a Thought Diary, an Activity Scheduler, Fun and Achievement planning, and guided modules for stress, anxiety, and depression. WellTrack Boost is deployed by college counseling centers and certified community behavioral health clinics, offering institutional single sign-on through a SAML integration surface. No public developer REST API or OpenAPI is currently published.
image: https://welltrack.com/wp-content/uploads/2022/08/logo-main.svg
layout: provider
modified: '2026-09-16'
name: Cyberpsyc
nav: Providers
network: true
overview: 'Cyberpsyc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Behavioral Health, Wellness, and Digital Therapeutics.


  Cyberpsyc''s developer surface includes support, engineering blog, getting-started guide, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyberpsyc/cyberpsyc-2026-07-25T211024.png
security:
- kind: domain-security
  name: Cyberpsyc Domain Security
  slug: cyberpsyc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cyberpsyc Trust Center
  slug: cyberpsyc-trust-center
  summary_line: HIPAA, GDPR
slug: cyberpsyc
tags:
- Company
- Mental Health
- Behavioral Health
- Wellness
- Digital Therapeutics
- CBT
- Healthcare
- Higher Education
- SSO
- Identity Federation
website: https://welltrack.com
---
