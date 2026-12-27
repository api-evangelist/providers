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
api_count: 1
apis:
- description: Partner API documentation for HolidayFox
  name: HolidayFox API
  slug: holidayfox-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/holidayfox-com/llms/holidayfox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/holidayfox-com-llms.txt
- group: other
  href: https://artifacts.apis.io/holidayfox-com/hosts/holidayfox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/holidayfox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/holidayfox-com/vendors/holidayfox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/holidayfox-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.holidayfox.com/en/pages/terms-and-conditions-guests
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.holidayfox.com/en/pages/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.holidayfox.com/en/partners/guides
- group: auth
  href: https://artifacts.apis.io/holidayfox-com/security/holidayfox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/holidayfox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://holidayfox.com/
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.holidayfox.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HolidayFox is a travel platform that lets users discover and book unique stays and experiences worldwide, including hotels, B&Bs, cottages, cabins, glamping sites, campsites, and a variety of activities. The service aims to provide direct bookings and personalized travel experiences across many destinations.
image: https://images.holidayfox.com/image/upload/f_auto,q_auto:eco,dpr_1.5/v1610385154/fe-static/zrp3fqohwnoxbgrsbt7v.jpg
layout: provider
modified: '2026-11-11'
name: HolidayFox
nav: Providers
network: true
overview: 'HolidayFox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Booking, Hospitality, Experience, and Vacation.


  HolidayFox''s developer surface includes documentation and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/holidayfox-com/holidayfox-com-2026-12-08T214841.png
security:
- kind: domain-security
  name: HolidayFox Domain Security
  slug: holidayfox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: holidayfox-com
tags:
- Travel
- Booking
- Hospitality
- Experience
- Vacation
website: https://holidayfox.com/
---
