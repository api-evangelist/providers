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
- description: Sitemetric developer portal providing API documentation for construction intelligence platform.
  name: Sitemetric API
  slug: sitemetric-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sitemetric/hosts/sitemetric-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sitemetric-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitemetric/vendors/sitemetric-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sitemetric-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sitemetric.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sitemetric.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sitemetric.com/news
- group: start
  title: ''
  type: Login
  url: https://us.sitemetric.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.sitemetric.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sitemetric.com/
- group: auth
  href: https://artifacts.apis.io/sitemetric/security/sitemetric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitemetric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sitemetric.com/
coverage:
  checked: '2026-12-21'
  detail: Developer portal at https://dev.sitemetric.com renders a React SPA, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://dev.sitemetric.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: Sitemetric provides integrated construction intelligence solutions, offering AI‑driven site access control, real‑time location tracking, badge management, safety monitoring, and field‑support tools. Their platform unifies hardware such as AI cameras with software dashboards to give construction managers 24/7 visibility, incident response, and data‑driven insights across mission‑critical builds.
image: https://cdn.prod.website-files.com/624b4fecdf2471d9560efbc6/6304e9030d2d7930b7b3a799_Webflow%20Thumbnail.jpg
layout: provider
modified: '2026-12-21'
name: Sitemetric
nav: Providers
network: true
overview: 'Sitemetric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Access Control, Badging, Real-Time Location System, AI Cameras, and Construction Intelligence.


  Sitemetric''s developer surface includes documentation and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sitemetric Domain Security
  slug: sitemetric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sitemetric
tags:
- Access Control
- Badging
- Real-Time Location System
- AI Cameras
- Construction Intelligence
- Workforce Management
- Security
- Integration
website: https://www.sitemetric.com/
---
