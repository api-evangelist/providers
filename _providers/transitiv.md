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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/transitiv/hosts/transitiv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transitiv-hosts.yml
- group: auth
  href: https://artifacts.apis.io/transitiv/security/transitiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transitiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transitiv.io
- group: start
  title: ''
  type: Login
  url: https://fit.transitiv.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transitiv
coverage:
  checked: '2026-12-25'
  detail: Transitiv sells a hosted franchise analytics service (the Cozee app at fit.transitiv.io, which 302s to its login and returns its own 404 page for /api, /openapi.json, /swagger.json, /api-docs and /graphql), and no API reference, developer docs or published contract exists; transitiv.io itself failed the TLS handshake on 2026-12-25.
  evidence:
  - status: 302
    url: https://fit.transitiv.io/
  - status: 404
    url: https://fit.transitiv.io/openapi.json
  - status: 404
    url: https://fit.transitiv.io/api
  - status: 0
    url: https://transitiv.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Transitiv is an Atlanta-based analytics and data warehousing company for franchises and multi-location businesses. It integrates a franchise network's data sources and delivers custom dashboards, insights, leaderboards, goals and weekly report cards, with data experts who consult on each franchise's data needs. Its web application, branded Cozee, is served from fit.transitiv.io.
image: https://media.licdn.com/dms/image/v2/C4D0BAQGefLjQ5vmiog/company-logo_200_200/company-logo_200_200/0/1631326835221?e=2147483647&v=beta&t=TV19EIWnHsdM7amNG0RJuLsxZa95Wfg4CqFL0qmugIM
layout: provider
modified: '2026-12-25'
name: Transitiv
nav: Providers
network: true
overview: Transitiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Data Warehousing, Franchises, and Business Intelligence.
plans:
- name: Transitiv Plans Pricing
  plan_count: 0
  slug: transitiv-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transitiv Domain Security
  slug: transitiv-domain-security
  summary_line: DMARC
slug: transitiv
tags:
- Company
- Analytics
- Data Warehousing
- Franchises
- Business Intelligence
- Dashboards
website: https://transitiv.io
---
