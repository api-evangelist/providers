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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sign-in-gated API documentation for the all.health (formerly Jawbone Health) platform. docs.all.health is a Swagger UI app titled 'Jawbone Health API Documentation'; its public JavaScript lists Swagge
  name: all.health (Jawbone Health) Platform API
  slug: allhealth-jawbone-health-platform-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/allhealth/hosts/allhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/allhealth/vendors/allhealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allhealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/allhealth/security/allhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://all.health/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.all.health/
- group: start
  title: ''
  type: Login
  url: https://all.health/sign
- group: operate
  title: ''
  type: Support
  url: https://all.health/contact-us
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/all.health
- group: commercial
  title: ''
  type: TermsOfService
  url: https://all.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://all.health/privacy
created: '2026-12-09'
description: 'all.health is a US digital-health company whose ICM (Integrated Continuous Management) platform links patients to their care teams through continuous remote monitoring: an FDA-recognized system pairs clinical-grade wearable technology with analysis of 24/7 vitals and biometric data, screens for risk of disease, and uses AI models to give clinicians actionable insights inside their clinical workflows. It partners with health systems and providers. Its documentation host, docs.all.health, is titled ''Jawbone Health API Documentation'' and sits behind an email/password sign-in, so no public API reference is published. Backed by SignalFire (harvest source: vc-portfolio).'
layout: provider
modified: '2026-12-09'
name: all.health
nav: Providers
network: true
overview: 'all.health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Remote Patient Monitoring, and Wearables.


  all.health''s developer surface includes documentation, support, and 8 more developer resources.'
plans:
- name: all.health Plans Pricing
  plan_count: 0
  slug: allhealth-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: all.health Rate Limits
  slug: allhealth-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 12.1
      score: 8.8
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: all.health Domain Security
  slug: allhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: allhealth
tags:
- Company
- Healthcare
- Digital Health
- Remote Patient Monitoring
- Wearables
- Continuous Care
- Artificial Intelligence
website: https://all.health/
---
