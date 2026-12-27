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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Medfar Clinical Solutions providing API documentation and resources.
  name: Medfar Clinical Solutions API
  slug: medfar-clinical-solutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/medfarclinicalsolutions/vendors/medfarclinicalsolutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/medfarclinicalsolutions-vendors.yml
- group: agent
  href: https://artifacts.apis.io/medfarclinicalsolutions/well-known/medfarclinicalsolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medfarclinicalsolutions-well-known.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.medfarsolutions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medfarsolutions.com/fr/politique-de-confidentialite/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.medfarsolutions.com/
- group: other
  href: https://artifacts.apis.io/medfarclinicalsolutions/hosts/medfarclinicalsolutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/medfarclinicalsolutions-hosts.yml
- group: auth
  href: https://artifacts.apis.io/medfarclinicalsolutions/security/medfarclinicalsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medfarclinicalsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medfarsolutions.com/
coverage:
  checked: '2026-12-19'
  detail: Developer portal at https://dev.medfarsolutions.com/html5 returns a JavaScript‑rendered SPA with no accessible OpenAPI spec.
  evidence:
  - status: 200
    url: https://dev.medfarsolutions.com/html5
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Medfarclinicalsolutions is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.medfarsolutions.com/wp-content/uploads/2023/03/medfar_solutions_home_hero.jpg
layout: provider
modified: '2026-12-15'
name: Medfarclinicalsolutions
nav: Providers
network: true
overview: 'Medfarclinicalsolutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Medfarclinicalsolutions'' developer surface includes documentation and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.2
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Medfarclinicalsolutions Domain Security
  slug: medfarclinicalsolutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medfarclinicalsolutions
tags:
- Company
website: https://www.medfarsolutions.com/
---
