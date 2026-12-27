---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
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
  url: https://mybrightwheel.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mybrightwheel.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/brightwheel/security/brightwheel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightwheel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mybrightwheel.com
- group: start
  title: ''
  type: SignUp
  url: https://schools.mybrightwheel.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brightwheel
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightwheel
- group: docs
  title: ''
  type: Documentation
  url: https://help.mybrightwheel.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://mybrightwheel.com/pricing/
- group: company
  title: ''
  type: GovernmentPartners
  url: https://mybrightwheel.com/government-and-network-partners/
created: '2026-07-03'
description: Brightwheel (mybrightwheel.com) is an all-in-one childcare and early education management platform used by childcare centers, preschools, and early-learning programs to run daily operations - attendance and check-in, digital daily sheets, tuition billing and payments, enrollment and admissions, staff/timecards, classroom (room) management, learning assessments, and real-time parent messaging and photo/video sharing. As of this catalog entry, Brightwheel does NOT publish a documented, self-serve public or partner developer API. There is no developer portal, API reference, API key signup, OpenAPI specification, or webhook documentation. The only Brightwheel API activity that is publicly acknowledged is bespoke, contract-scoped work built for individual government partners - for example a private API implemented to submit attendance and subsidy data to Iowa's childcare subsidy data system - and inbound integrations where Brightwheel pushes data into third-party products (e.g. staff
  timecards to Gusto for payroll). None of these expose a documented API surface that outside developers can build against. This entry is therefore an honest stub documenting the provider and its access model; no API definitions are asserted because none are publicly documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightwheel.png
layout: provider
modified: '2026-10-06'
name: Brightwheel
nav: Providers
network: true
overview: 'Brightwheel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Childcare, Early Education, Preschool, Child Care Management, and Attendance.


  Brightwheel''s developer surface includes engineering blog, signup flow, documentation, pricing, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 9.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightwheel/brightwheel-2026-07-25T203855.png
security:
- kind: domain-security
  name: Brightwheel Domain Security
  slug: brightwheel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brightwheel
tags:
- Childcare
- Early Education
- Preschool
- Child Care Management
- Attendance
- Billing
- Payments
- Parent Communication
- EdTech
website: https://mybrightwheel.com
---
