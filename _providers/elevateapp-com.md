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
  href: https://artifacts.apis.io/elevateapp-com/hosts/elevateapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elevateapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elevateapp-com/vendors/elevateapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elevateapp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://themindcompany.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://themindcompany.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://themindcompany.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://themindcompany.com/blog
- group: auth
  href: https://artifacts.apis.io/elevateapp-com/security/elevateapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elevateapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://themindcompany.com/apps/elevate
- group: commercial
  href: https://artifacts.apis.io/elevateapp-com/terms/elevateapp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elevateapp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elevateapp-com/privacy/elevateapp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elevateapp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elevateapp-com/eligibility/elevateapp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elevateapp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elevateapp-com/ai-preferences/elevateapp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elevateapp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elevateapp-com/data-license/elevateapp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elevateapp-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.elevateapp.com/mcp
  - status: 200
    url: https://elevateapp.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Elevate is a brain training app that offers personalized, science‑backed games to improve reading, writing, speaking, memory, math and problem‑solving skills. It provides a free version with daily three‑game workouts and a paid subscription that unlocks all 40+ games, memory training, longer custom workouts, advanced performance tracking and daily puzzles. The app is owned by The Mind Company.
image: https://themindcompany.com/opengraph-image.png
layout: provider
modified: '2026-10-25'
name: Elevate
nav: Providers
network: true
overview: 'Elevate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Brain Training, Mobile App, Health, Education, and Cognitive Science.


  Elevate''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/elevateapp-com/elevateapp-com-2026-11-03T131420.png
security:
- kind: domain-security
  name: Elevate Domain Security
  slug: elevateapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elevateapp-com
tags:
- Brain Training
- Mobile App
- Health
- Education
- Cognitive Science
website: https://themindcompany.com/apps/elevate
---
