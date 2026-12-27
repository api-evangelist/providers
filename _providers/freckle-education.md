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
  url: https://freckle.com
- group: start
  title: ''
  type: SignUp
  url: https://classroom.freckle.com/signup
- group: start
  title: ''
  type: Login
  url: https://classroom.freckle.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.renaissance.com/support-center/
- group: operate
  title: ''
  type: HelpCenter
  url: https://frecklehelp.renaissance.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.renaissance.com/resources/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renaissance.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.renaissance.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/freckle-education/security/freckle-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freckle-education-domain-security.yml
created: '2026-07-17'
description: Freckle is an adaptive learning platform from Renaissance that delivers differentiated, standards-aligned math and English Language Arts (ELA) practice for K-12 students. Teachers assign work and monitor progress while students practice at their own level, with the platform adapting question difficulty to each learner across 70,000+ math questions and 1,000+ ELA passages. Administrators manage rosters and dashboards at the school and district level. Freckle is a school- and classroom-facing application acquired by Renaissance Learning; it does not currently publish a public developer API, SDKs, or a developer portal, so this profile captures its identity, published web properties, and probed domain-security posture rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freckle-education.png
layout: provider
modified: '2026-07-19'
name: Freckle Education
nav: Providers
network: true
overview: 'Freckle Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Adaptive Learning.


  Freckle Education''s developer surface includes signup flow, support, engineering blog, and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freckle-education/freckle-education-2026-07-25T215124.png
security:
- kind: domain-security
  name: Freckle Education Domain Security
  slug: freckle-education-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: freckle-education
tags:
- Company
- Education
- EdTech
- K-12
- Adaptive Learning
- Mathematics
- English Language Arts
- Renaissance
website: https://freckle.com
---
