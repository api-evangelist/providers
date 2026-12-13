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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/umrahme/security/umrahme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umrahme-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/umrahme/well-known/umrahme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/umrahme-well-known.yml
- group: agent
  href: https://artifacts.apis.io/umrahme/llms/umrahme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/umrahme-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.umrahme.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.umrahme.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.umrahme.com/pages/en-us/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.umrahme.com/pages/en-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.umrahme.com/pages/en-us/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://login.umrahme.com/
created: '2026-07-17'
description: Umrahme is a consumer online travel platform from the Traveazy Group focused on the Umrah pilgrimage, letting pilgrims across the GCC, UK, US, Europe, and Egypt book complete Umrah packages as well as individual hotels in Makkah and Madinah, Haramain high-speed train tickets, ground transfers, holiday add-ons, and travel eSIMs. The company is an Accel portfolio company and operates a companion B2B portal for travel agents, mobile apps on iOS and Android, and a travel-guide blog, but publishes no public developer or API program.
image: https://media-distribution.traveazy.com/agency/646f0f3f836d2cdd8c8185ed/branding/og.jpg
layout: provider
modified: '2026-07-21'
name: Umrahme
nav: Providers
network: true
overview: 'Umrahme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Umrah, and Pilgrimage.


  Umrahme''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/umrahme/umrahme-2026-10-11T194033.png
security:
- kind: domain-security
  name: Umrahme Domain Security
  slug: umrahme-domain-security
  summary_line: TLSv1.3
slug: umrahme
tags:
- Company
- Consumer
- Travel
- Umrah
- Pilgrimage
- Hotels
- Trains
- Transfers
- Booking
website: https://www.umrahme.com/
---
