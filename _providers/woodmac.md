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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation referenced from developer.woodmac.com (no machine-readable spec discovered)
  name: Wood Mackenzie API
  slug: wood-mackenzie-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/woodmac/well-known/woodmac-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/woodmac-support-security.txt
- group: auth
  href: https://artifacts.apis.io/woodmac/well-known/woodmac-lens-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/woodmac-lens-help-security.txt
- group: agent
  href: https://artifacts.apis.io/woodmac/well-known/woodmac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woodmac-well-known.yml
- group: other
  href: https://artifacts.apis.io/woodmac/hosts/woodmac-hosts.yml
  title: ''
  type: Hosts
  url: hosts/woodmac-hosts.yml
- group: other
  href: https://artifacts.apis.io/woodmac/vendors/woodmac-vendors.yml
  title: ''
  type: Vendors
  url: vendors/woodmac-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.woodmac.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.woodmac.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.woodmac.com/news/editorial/week-2/
- group: start
  title: ''
  type: Login
  url: https://identity.woodmac.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://developer.woodmac.com/
- group: auth
  href: https://artifacts.apis.io/woodmac/security/woodmac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woodmac-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.woodmac.com
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host despite probing known paths.
  evidence:
  - status: 401
    url: https://api.woodmac.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wood Mackenzie provides data, analytics, and advisory services for the global natural resources sector, delivering insights, market intelligence, and strategic guidance to help clients make informed decisions across energy, metals, and mining industries. Their platform combines high‑quality datasets, expert analysis, and consulting solutions to support strategic planning, risk assessment, and investment evaluation.
image: https://www.woodmac.com/cdn-cgi/image/width=800,height=480,fit=cover,gravity=auto,quality=70,format=auto/https://www.woodmac.com/globalassets/wm_ogimage.jpg
layout: provider
modified: '2026-11-28'
name: Wood Mackenzie
nav: Providers
network: true
overview: 'Wood Mackenzie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Energy, and Mining.


  Wood Mackenzie''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 13.2
      score: 14.4
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wood Mackenzie Domain Security
  slug: woodmac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: woodmac
tags:
- Company
- Data
- Analytics
- Energy
- Mining
- Consulting
website: https://www.woodmac.com
---
