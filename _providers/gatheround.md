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
  href: https://artifacts.apis.io/gatheround/security/gatheround-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatheround-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gatheround.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://gatheround.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gatheround.com/groups/new?source=home
- group: start
  title: ''
  type: Login
  url: https://gatheround.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://gatheround.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://come.gatheround.com/help
- group: operate
  title: ''
  type: Support
  url: https://come.gatheround.com/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gatheround.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gatheround.com/privacy
- group: commercial
  href: https://artifacts.apis.io/gatheround/terms/gatheround-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gatheround-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gatheround/privacy/gatheround-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gatheround-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gatheround/eligibility/gatheround-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gatheround-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gatheround/data-license/gatheround-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gatheround-data-license.yml
created: '2026-07-17'
description: Gatheround (formerly Icebreaker) is a video meeting platform for engaging, interactive, and inclusive virtual gatherings — team all-hands, onboarding, workshops, learning sessions, and community events. It layers structured agendas, breakout rooms, group shares, Q&A, polls, quizzes, and photo booths on top of video, with recording, moderation, upvoting, and ready-made templates aimed at people-operations, community, and team leaders. Founded in 2018 and backed by Bloomberg Beta and Salesforce Ventures, Gatheround was acquired by Donut in December 2024. The company publishes no public API or developer platform; this profile captures its public web presence and probed domain-security posture.
image: https://storage.googleapis.com/gatheround-public/product/opengraph/home-new.png
layout: provider
modified: '2026-07-19'
name: Gatheround
nav: Providers
network: true
overview: 'Gatheround is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Conferencing, Online Meetings, Team Engagement, and Community.


  Gatheround''s developer surface includes pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/gatheround/gatheround-2026-07-25T215504.png
security:
- kind: domain-security
  name: Gatheround Domain Security
  slug: gatheround-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gatheround
tags:
- Company
- Video Conferencing
- Online Meetings
- Team Engagement
- Community
- Collaboration
- Employee Engagement
- Remote Work
website: https://gatheround.com/
---
