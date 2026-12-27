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
  href: https://artifacts.apis.io/simply/security/simply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellosimply.com
created: '2026-07-17'
description: Simply (hellosimply.com) is a consumer creative-learning company that makes AI-powered mobile apps for teaching music and art to beginners, with the stated mission of making the pursuit of creative hobbies simple and fun for all. Its product suite spans Simply Piano, Simply Guitar, Simply Sing, and the free Simply Tune tuner for music, plus Simply Draw for art, and a set of emerging extended-reality experiences including Simply Piano XR, Simply Piano for Apple Vision Pro and Google Android XR, and Simply Draw for Meta AI Glasses. Backed by GV, Simply is a direct-to-consumer subscription business and does not publish a public developer API, SDK, or developer portal; press inquiries are handled at press@hellosimply.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simply.png
layout: provider
modified: '2026-07-21'
name: Simply
nav: Providers
network: true
overview: Simply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Music Education, Art Education, and Mobile App.
random_paper: 30
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 18.4
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simply/simply-2026-09-02T155552.png
security:
- kind: domain-security
  name: Simply Domain Security
  slug: simply-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simply
tags:
- Company
- Consumer
- Music Education
- Art Education
- Mobile App
- Creative Learning
- Artificial Intelligence
- Extended Reality
website: https://www.hellosimply.com
---
