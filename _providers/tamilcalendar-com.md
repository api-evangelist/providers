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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tamilcalendar-com/hosts/tamilcalendar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tamilcalendar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tamilcalendar-com/vendors/tamilcalendar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tamilcalendar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tamilcalendar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tamilcalendar.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://tamilcalendar.com/guides
- group: company
  title: ''
  type: Blog
  url: https://tamilcalendar.com/blog/
- group: auth
  href: https://artifacts.apis.io/tamilcalendar-com/security/tamilcalendar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamilcalendar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tamilcalendar.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://tamilcalendar.com/api/mcp
  - status: 200
    url: https://tamilcalendar.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Tamil Calendar provides free Tamil Panchangam (calendar) data, including daily tithi, nakshatra, sunrise/sunset times, festivals, muhurtham (auspicious timings), and astrology tools. Established in 2015, it serves users worldwide with accurate astronomical calculations using Swiss Ephemeris and Lagrange algorithms, offering web and mobile access in multiple languages.
image: https://tamilcalendar.com/og-image.png
layout: provider
modified: '2026-11-26'
name: Tamil Calendar
nav: Providers
network: true
overview: 'Tamil Calendar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tamil, Calendar, Panchangam, Astrology, and Free.


  Tamil Calendar''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 9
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
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tamil Calendar Domain Security
  slug: tamilcalendar-com-domain-security
  summary_line: TLSv1.3
slug: tamilcalendar-com
tags:
- Tamil
- Calendar
- Panchangam
- Astrology
- Free
website: https://tamilcalendar.com/
---
