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
  href: https://artifacts.apis.io/getsetup/security/getsetup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsetup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getsetup.io
- group: operate
  title: ''
  type: Support
  url: https://www.getsetup.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.getsetup.io/help
- group: start
  title: ''
  type: Login
  url: https://www.getsetup.io/login
created: '2026-07-17'
description: GetSetUp is a consumer education platform delivering live, interactive online classes designed specifically for older adults. Learners join expert-led sessions to build digital skills, stay physically and mentally active, pursue hobbies, and connect with a global community of peers. The catalog spans technology how-tos, health and wellness, finance, creativity, and social classes, offered in multiple languages across regions. GetSetUp partners with health plans, employers, libraries, and government programs to make classes accessible. Backed by Cowboy Ventures, it operates a business-to-consumer learning experience rather than a public developer API; this profile tracks its public web surface for the API Evangelist network.
image: https://www.getsetup.io/images/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: GetSetup
nav: Providers
network: true
overview: 'GetSetup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and E-Learning.


  GetSetup''s developer surface includes support and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.5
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
screenshot: https://apis.io/screenshots/getsetup/getsetup-2026-07-25T215742.png
security:
- kind: domain-security
  name: GetSetup Domain Security
  slug: getsetup-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getsetup
tags:
- Company
- Consumer
- Education
- EdTech
- E-Learning
- Live Classes
- Older Adults
- Health and Wellness
website: https://www.getsetup.io
---
