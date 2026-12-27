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
  url: https://www.artemishealth.com/blog/rss.xml
- group: other
  title: Nomi Health
  type: ParentCompany
  url: https://apis.io/providers/nomi-health/
- group: auth
  href: https://artifacts.apis.io/artemis-health/security/artemis-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artemis-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artemishealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.artemishealth.com/insights/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artemishealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.artemishealth.com/auth/login
- group: operate
  title: ''
  type: Support
  url: https://www.artemishealth.com/company/contact-us
- group: other
  href: https://artifacts.apis.io/artemis-health/privacy/artemis-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artemis-health-privacy-policy.yml
created: '2026-07-17'
description: Artemis Health (now Artemis by Nomi Health) is a healthcare data analytics platform that helps employers, benefits advisors, and health plans see every healthcare dollar clearly, cut waste, and improve care for their members. The platform unifies medical, pharmacy, and other benefits data to deliver cost analysis, program evaluation, automated reporting, custom analytics, and social-determinants-of-health insights for self-insured organizations. Artemis was acquired by Nomi Health in 2022. The product is a login-gated B2B SaaS application; no public developer API, SDKs, or documentation surface is published. This profile was surfaced as a portfolio company of bessemer-venture-partners and enriched with the verifiable public identity, link, and domain-security signals available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/artemis-health.png
layout: provider
modified: '2026-10-06'
name: Artemis Health
nav: Providers
network: true
overview: 'Artemis Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Analytics, Health Data, and Employee Benefits.


  Artemis Health''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artemis-health/artemis-health-2026-07-25T201319.png
security:
- kind: domain-security
  name: Artemis Health Domain Security
  slug: artemis-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artemis-health
tags:
- Company
- Healthcare
- Analytics
- Health Data
- Employee Benefits
- Data Intelligence
- Health Plans
website: https://www.artemishealth.com/
---
