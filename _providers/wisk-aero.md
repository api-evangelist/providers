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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/wisk-aero/security/wisk-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisk-aero-domain-security.yml
- group: company
  title: Wisk Aero Website
  type: Website
  url: https://wisk.aero/
- group: company
  title: About Wisk
  type: About
  url: https://wisk.aero/about/
- group: company
  title: Newsroom
  type: Blog
  url: https://wisk.aero/news/
- group: other
  title: Aircraft (Generation 6)
  type: Product
  url: https://wisk.aero/aircraft/
- group: other
  title: Autonomy
  type: Technology
  url: https://wisk.aero/autonomy/
- group: other
  title: Safety
  type: Safety
  url: https://wisk.aero/safety/
- group: start
  title: Communities
  type: Portal
  url: https://wisk.aero/community/
- group: company
  title: Careers
  type: Careers
  url: https://wisk.aero/careers/
- group: operate
  title: Contact
  type: Contact
  url: https://wisk.aero/contact/
- group: other
  title: Boeing (Parent Company)
  type: Parent
  url: https://www.boeing.com/
- group: other
  title: FAA Newsroom (Certification Tracking)
  type: Regulator
  url: https://www.faa.gov/newsroom
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/wisk-aero/
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/wiskaero
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/@WiskAero
- group: company
  title: Instagram
  type: Instagram
  url: https://www.instagram.com/wiskaero/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://wisk.aero/terms-of-use/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://wisk.aero/privacy-policy/
created: '2026-05-23'
description: 'Wisk Aero is an autonomous, all-electric eVTOL air taxi developer and a wholly-owned subsidiary of The Boeing Company. Wisk is developing its Generation 6 aircraft, a four-passenger self-flying eVTOL designed to operate under human supervisor oversight from a multi-vehicle supervision center, pursuing certification under three FAA programs: Type Certification, Production Certification, and Operation Certification. Wisk evolved from earlier Kitty Hawk programs and has logged over 1,750 autonomous test flights across five aircraft generations since 2010. Announced launch communities include Houston, Texas and Brisbane, Australia (in support of the 2032 Olympic and Paralympic Games). In March 2026 Wisk was selected by the White House to help lead the safe U.S. introduction of autonomous air taxi flight. Wisk is hardware- and operations-focused, with no public consumer or developer APIs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wisk-aero.png
layout: provider
modified: '2026-05-23'
name: Wisk Aero
nav: Providers
network: true
overview: 'Wisk Aero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advanced Air Mobility, Aerospace, Air Taxi, Autonomy, and Boeing.


  Wisk Aero''s developer surface includes engineering blog, developer portal, YouTube channel, and 15 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.7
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
screenshot: https://apis.io/screenshots/wisk-aero/wisk-aero-2026-06-20T201536.png
security:
- kind: domain-security
  name: Wisk Aero Domain Security
  slug: wisk-aero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wisk-aero
tags:
- Advanced Air Mobility
- Aerospace
- Air Taxi
- Autonomy
- Boeing
- eVTOL
- Electric Aviation
- FAA Certification
- Self-Flying
- Urban Air Mobility
website: https://wisk.aero/
---
