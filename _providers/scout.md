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
  type: Blog
  url: https://www.scout.space/newsroom
- group: auth
  href: https://artifacts.apis.io/scout/security/scout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scout.space/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scout.space/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scout.space/terms
- group: other
  title: ''
  type: Company
  url: https://www.linkedin.com/company/scoutdotspace
- group: commercial
  href: https://artifacts.apis.io/scout/terms/scout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scout/privacy/scout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scout/eligibility/scout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scout/ai-preferences/scout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scout-ai-preferences.yml
created: '2026-07-17'
description: Scout (Scout Space) is a Techstars- and venture-backed space technology company founded in 2019 that builds next-generation orbital sensing and autonomy for Space Domain Awareness (SDA). Its in-space products, first launched in 2021, let spacecraft see and understand objects around them through electro-optical and infrared sensors (the Owl long-range SDA sensor line), edge processing hardware, mission autonomy software developed with the U.S. Space Force, and mission-design analysis. Scout supplies cross-orbit intelligence and dynamic space operations to government and commercial operators and has been awarded multiple AFWERX SBIR and USSF TACFI contracts. Scout does not publish a public developer API, SDK, or developer portal; this profile captures its identity and domain-security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scout.png
layout: provider
modified: '2026-10-06'
name: Scout
nav: Providers
network: true
overview: 'Scout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Satellite, and Space Domain Awareness.


  Scout''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scout/scout-2026-09-02T154554.png
security:
- kind: domain-security
  name: Scout Domain Security
  slug: scout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scout
tags:
- Company
- Space
- Aerospace
- Satellite
- Space Domain Awareness
- Defense
- Sensors
- Autonomy
website: https://scout.space/
---
