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
  url: https://www.coursehero.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coursehero
- group: operate
  title: ''
  type: Support
  url: https://support.coursehero.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coursehero.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coursehero.com/privacy/
- group: auth
  href: https://artifacts.apis.io/course-hero/security/course-hero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/course-hero-domain-security.yml
created: '2026-07-17'
description: Course Hero is an online learning platform where students and educators access more than 25 million course-specific study resources — practice problems, study guides, class notes, step-by-step explanations, essays, and lab reports — alongside 24/7 tutoring and AI-assisted study tools. Founded in 2006 by Andrew Grauer at Cornell University and headquartered in Redwood City, California, Course Hero is part of Learneo, a family of learning and productivity brands that also includes QuillBot, Symbolab, LitCharts, CliffsNotes, Scribbr, Bartleby, and LanguageTool. Course Hero exposes only internal, undocumented web APIs (under /api/) that power its consumer web and mobile apps; it publishes no public developer program, OpenAPI specification, SDKs, or partner API. This profile was surfaced as a portfolio company of D1 Capital, Sierra Ventures, and SV Angel.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/course-hero.png
layout: provider
modified: '2026-07-18'
name: Course Hero
nav: Providers
network: true
overview: 'Course Hero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, Learning, and Study Resources.


  Course Hero''s developer surface includes support and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 18.4
      score: 11.0
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.67
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/course-hero/course-hero-2026-07-25T210517.png
security:
- kind: domain-security
  name: Course Hero Domain Security
  slug: course-hero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: course-hero
tags:
- Company
- EdTech
- Education
- Learning
- Study Resources
- Tutoring
- Artificial Intelligence
- Consumer
website: https://www.coursehero.com
---
