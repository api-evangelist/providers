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
  url: https://equipboard.com
- group: start
  title: ''
  type: SignUp
  url: https://equipboard.com/users/sign_up
- group: start
  title: ''
  type: Login
  url: https://equipboard.com/login
- group: operate
  title: ''
  type: Support
  url: https://equipboard.com/about/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://equipboard.com/about/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equipboard.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equipboard.com/about/privacy
- group: auth
  href: https://artifacts.apis.io/equipboard/security/equipboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equipboard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/equipboard/llms/equipboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equipboard-llms.txt
- group: commercial
  href: https://artifacts.apis.io/equipboard/terms/equipboard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equipboard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equipboard/privacy/equipboard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equipboard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equipboard/eligibility/equipboard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equipboard-eligibility.yml
created: '2026-07-17'
description: Equipboard is a community-sourced music-gear discovery platform where musicians, producers, and DJs find the equipment behind the music. Members browse the gear their favorite artists play — guitars, effects pedals, synthesizers, DAWs, plug-ins, microphones, drum machines, and keyboards — build and share their own rigs and gear lists, read and write reviews, and follow buy-links to retailers. Equipboard is built by musicians for musicians and monetizes primarily through affiliate relationships (including the Amazon Associates Program). Recent product work adds album- and track-level gear attribution. The company is backed by 500 Global. Equipboard does not currently publish a public developer API; this profile is maintained by the API Evangelist network and enriched from Equipboard's public web surface.
image: https://equipboard.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Equipboard
nav: Providers
network: true
overview: 'Equipboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Musical Instruments, Music Gear, and Community.


  Equipboard''s developer surface includes signup flow, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/equipboard/equipboard-2026-07-25T213547.png
security:
- kind: domain-security
  name: Equipboard Domain Security
  slug: equipboard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: equipboard
tags:
- Company
- Music
- Musical Instruments
- Music Gear
- Community
- Discovery
- Reviews
- Consumer
- Entertainment
- Affiliates
website: https://equipboard.com
---
