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
  href: https://artifacts.apis.io/folx-health/security/folx-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/folx-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://folxhealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.folxhealth.com/library
- group: operate
  title: ''
  type: Support
  url: https://support.folxhealth.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.folxhealth.com/app/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://folxhealth.com/legal/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://folxhealth.com/legal/privacy/
- group: commercial
  href: https://artifacts.apis.io/folx-health/terms/folx-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/folx-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/folx-health/privacy/folx-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/folx-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/folx-health/eligibility/folx-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/folx-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/folx-health/ai-preferences/folx-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/folx-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/folx-health/data-license/folx-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/folx-health-data-license.yml
created: '2026-07-17'
description: FOLX Health is a virtual healthcare platform built for and by the LGBTQIA+ community, delivering clinician-led care through a predominantly queer and trans network of providers. Its consumer services span gender-affirming hormone therapy (HRT), PrEP and sexual & reproductive health, primary care, mental health and therapy, and fertility and family building, plus care navigation, a peer community platform, and secure provider messaging. Members access care through the web and iOS/Android apps with same or next-day appointments and insurance acceptance. FOLX is a direct-to-consumer digital health company and, as of this profile, does not publish a public developer API, developer portal, or OpenAPI specification. This entry was surfaced as a portfolio company of Bessemer Venture Partners and enriched from its public web presence.
image: https://cdn.prod.website-files.com/645a9a938036903338cefa87/64ca8b092efce4cd9ad9a4e2_OG-FOLX.png
layout: provider
modified: '2026-07-19'
name: Folx Health
nav: Providers
network: true
overview: 'Folx Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, LGBTQIA+, Telehealth, and Digital Health.


  Folx Health''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/folx-health/folx-health-2026-07-25T214910.png
security:
- kind: domain-security
  name: Folx Health Domain Security
  slug: folx-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: folx-health
tags:
- Company
- Healthcare
- LGBTQIA+
- Telehealth
- Digital Health
- Gender-Affirming Care
- Mental Health
- Primary Care
website: https://folxhealth.com/
---
