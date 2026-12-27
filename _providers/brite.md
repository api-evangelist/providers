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
  href: https://artifacts.apis.io/brite/security/brite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gobrite.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://gobrite.io/plans/
- group: company
  title: ''
  type: Blog
  url: https://gobrite.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gobrite.io/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://gobrite.io/try-our-free-demo/
- group: other
  href: https://artifacts.apis.io/brite/privacy/brite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brite-privacy-policy.yml
created: '2026-07-17'
description: Brite is a white-label learning management system (LMS) platform for STEM education, giving educators, academies, and learning centers a single operational tool to run computer-science programs in game and web development. It bundles a ready-made curriculum, classroom and roster management, student progress reporting, and teacher accounts, replacing spreadsheets and disparate software with one branded platform. Brite is offered on free, per-student Professional, and custom school/district tiers. Surfaced as a Techstars portfolio company and added to the API Evangelist network; no public developer API, OpenAPI, or documentation surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brite.png
layout: provider
modified: '2026-07-18'
name: Brite
nav: Providers
network: true
overview: 'Brite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, LMS, and STEM.


  Brite''s developer surface includes pricing, engineering blog, signup flow, and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brite/brite-2026-07-25T203924.png
security:
- kind: domain-security
  name: Brite Domain Security
  slug: brite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brite
tags:
- Company
- Education
- EdTech
- LMS
- STEM
- Curriculum
- Coding Education
website: https://gobrite.io/
---
