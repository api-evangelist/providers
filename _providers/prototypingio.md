---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/prototypingio/security/prototypingio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prototypingio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prototyping.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prototyping.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prototyping.io/terms
- group: other
  title: ''
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/prototypingio
- group: commercial
  href: https://artifacts.apis.io/prototypingio/terms/prototypingio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prototypingio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prototypingio/privacy/prototypingio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prototypingio-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/prototypingio/data-license/prototypingio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prototypingio-data-license.yml
created: '2026-07-17'
description: Prototyping.io is a Y Combinator (Spring 2026) startup building AI-driven autonomous manufacturing for mechanical parts. The platform converts CAD designs into finished physical parts by automating design-for-manufacturability analysis, manufacturability evaluation, production planning, machine execution, and quality control across CNC machining, sheet metal, 3D printing, injection molding, extrusion, and die casting. Founded by Revanth Bodepudi (CEO) and Prerit Oberai (CTO) in the San Francisco Bay Area, it targets hardware teams in robotics, AI infrastructure, energy, automotive, and defense, aiming to cut hardware iteration cycles from weeks to days with no minimum order quantities and tight tolerances. The company is in early-access/waitlist stage and does not yet publish a public API, developer portal, SDK, or documentation surface.
image: https://prototyping.io/favicon.png
layout: provider
modified: '2026-07-20'
name: Prototyping.io
nav: Providers
network: true
overview: Prototyping.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Hardware, CNC Machining, and 3D Printing.
random_paper: 7
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prototypingio/prototypingio-2026-09-02T152231.png
security:
- kind: domain-security
  name: Prototyping.io Domain Security
  slug: prototypingio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prototypingio
tags:
- Company
- Manufacturing
- Hardware
- CNC Machining
- 3D Printing
- Artificial Intelligence
- Y Combinator
website: https://prototyping.io/
---
