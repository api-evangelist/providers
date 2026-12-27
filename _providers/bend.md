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
- group: other
  href: https://artifacts.apis.io/bend/hosts/bend-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bend-hosts.yml
- group: other
  href: https://artifacts.apis.io/bend/vendors/bend-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bend-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bend.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.bend.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bend.com/privacy
- group: auth
  href: https://artifacts.apis.io/bend/security/bend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bend.com
- group: commercial
  href: https://artifacts.apis.io/bend/terms/bend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bend/privacy/bend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bend/eligibility/bend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bend/ai-preferences/bend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bend-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bend/data-license/bend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bend-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Bend provides a mobile app but does not offer a public developer program or API.
  evidence:
  - status: 200
    url: https://bend.com
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: Bend is a mobile application company offering a daily stretching and movement platform. The Bend app provides guided routines, video demonstrations, and progress tracking to help users improve flexibility, reduce pain, and maintain an active lifestyle. With millions of downloads, Bend targets a broad audience from beginners to athletes, emphasizing simplicity, affordability, and personalized workout plans.
image: https://bend.com/images/bend-preview.png
layout: provider
modified: '2026-09-27'
name: Bend
nav: Providers
network: true
overview: 'Bend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fitness, Mobile App, and Wellness.


  Bend''s developer surface includes support and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.5
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bend/bend-2026-10-11T101900.png
security:
- kind: domain-security
  name: Bend Domain Security
  slug: bend-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bend
tags:
- Company
- Health
- Fitness
- Mobile App
- Wellness
website: https://bend.com
---
