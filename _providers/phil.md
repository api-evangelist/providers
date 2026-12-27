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
  url: https://www.phil.us
- group: start
  title: ''
  type: Login
  url: https://my.phil.us/
- group: operate
  title: ''
  type: Support
  url: https://philhelp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.phil.us/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phil.us/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phil.us/terms/
- group: auth
  href: https://artifacts.apis.io/phil/security/phil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phil-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/phil/terms/phil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/phil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/phil/privacy/phil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/phil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/phil/eligibility/phil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/phil-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/phil/ai-preferences/phil-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/phil-ai-preferences.yml
created: '2026-07-17'
description: PHIL (PHILRx) is a healthtech company operating a digital hub and direct-to-patient platform that helps pharmaceutical brands maximize prescription starts, insurance coverage, affordability, and medication adherence. Its all-in-one platform connects pharma manufacturers, patients, and healthcare providers to streamline the prescription access experience, run affordable direct-to-patient and cash-pay programs, and improve commercial performance across the medication access journey. PHIL is a portfolio company of Uncork Capital. As of this enrichment pass it exposes no public developer API, SDK, or documentation surface; this profile captures its identity and probed domain-security posture.
image: https://phil.us/og-social-image.png
layout: provider
modified: '2026-07-20'
name: Phil
nav: Providers
network: true
overview: 'Phil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Pharmacy, and Direct-to-Patient.


  Phil''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.5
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
screenshot: https://apis.io/screenshots/phil/phil-2026-09-02T151142.png
security:
- kind: domain-security
  name: Phil Domain Security
  slug: phil-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: phil
tags:
- Company
- Healthcare
- Health Tech
- Pharmacy
- Direct-to-Patient
- Medication Access
- Digital Health
- Prescriptions
website: https://www.phil.us
---
