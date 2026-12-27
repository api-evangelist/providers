---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cabana/security/cabana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cabanapools.com
- group: commercial
  title: ''
  type: Pricing
  url: https://quote.cabanapools.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cabanapools.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cabanapools.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://cabanapools.com/resources/
- group: commercial
  href: https://artifacts.apis.io/cabana/terms/cabana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cabana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cabana/privacy/cabana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cabana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cabana/eligibility/cabana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cabana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cabana/ai-preferences/cabana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cabana-ai-preferences.yml
created: '2026-07-17'
description: Cabana Pools is a California pool-service company providing recurring maintenance, repair, and equipment installation for residential swimming pools across San Diego, Los Angeles, Orange County, and Sacramento. Services include weekly cleaning, filter maintenance, chemical balancing, algae removal, and repair of pumps, heaters, filters, and automation systems, delivered by CPO-certified technicians with photo documentation and chemical reports after each visit. The company offers an instant online pricing quote tool. No public API or developer surface is currently published; this profile is maintained as an API Evangelist network lead.
image: https://cabanapools.com/wp-content/uploads/2024/10/social-media-image.png
layout: provider
modified: '2026-07-18'
name: Cabana
nav: Providers
network: true
overview: 'Cabana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pool Services, Home Services, Maintenance, and California.


  Cabana''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cabana/cabana-2026-07-25T204156.png
security:
- kind: domain-security
  name: Cabana Domain Security
  slug: cabana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cabana
tags:
- Company
- Pool Services
- Home Services
- Maintenance
- California
- Local Services
website: https://cabanapools.com
---
