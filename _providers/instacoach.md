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
  href: https://artifacts.apis.io/instacoach/security/instacoach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instacoach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instacoach.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instacoach.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instacoach.com/terms-of-service
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/instacoach/id6479509952
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.instacoach.clientApp
- group: other
  href: https://artifacts.apis.io/instacoach/privacy/instacoach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instacoach-privacy-policy.yml
created: '2026-07-17'
description: 'Instacoach is an AI-powered baseball training app that generates personalized, on-demand workout programs for athletes across hitting, pitching, arm care, fielding, catching, lifting, and mental performance. Programs are built by college and pro athletes and adapt to the user''s equipment and goals, with short guided drills, progress tracking, and stat logging. It is delivered as consumer iOS and Android apps plus a web experience, and also offers team training programs for coaches. Sector: consumer sports/fitness technology. Backed by GGV Capital. No public developer API surface was found during enrichment (no api./developer./docs. host, no /.well-known, llms.txt, or OpenAPI).'
image: https://storage.googleapis.com/instacoach-static-public-assets/preview.png
layout: provider
modified: '2026-07-19'
name: Instacoach
nav: Providers
network: true
overview: Instacoach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Sports, Baseball, and Training.
random_paper: 13
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instacoach/instacoach-2026-07-25T222558.png
security:
- kind: domain-security
  name: Instacoach Domain Security
  slug: instacoach-domain-security
  summary_line: TLSv1.3 · HSTS
slug: instacoach
tags:
- Company
- Consumer
- Sports
- Baseball
- Training
- Fitness
- Artificial Intelligence
- Mobile App
- Coaching
website: https://instacoach.com/
---
