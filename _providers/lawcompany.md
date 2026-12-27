---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/lawcompany/plans/lawcompany-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawcompany-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lawcompany/hosts/lawcompany-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawcompany-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://lawcompany.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://lawcompany.com/blog/
- group: auth
  href: https://artifacts.apis.io/lawcompany/security/lawcompany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawcompany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawcompany.com
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec locations.
  evidence:
  - status: 404
    url: https://lawcompany.com/openapi.json
  - status: 307
    url: https://app.lawcompany.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: LawCompany provides on-demand legal assistance services, offering real‑time query support, dedicated virtual legal resources, and comprehensive legal research and writing. Their platform connects attorneys with experienced professionals to streamline document preparation, case strategy, and compliance tasks, aiming to reduce turnaround time and operational overhead for law firms and corporate legal departments.
image: https://lawcompany.com/wp-content/uploads/2023/07/team_02.jpg
layout: provider
modified: '2026-12-05'
name: LawCompany
nav: Providers
network: true
overview: 'LawCompany is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, On-Demand, Real Time Support, and Virtual Assistant.


  LawCompany''s developer surface includes pricing, engineering blog, and 4 more developer resources.'
plans:
- name: LawCompany Plans Pricing
  plan_count: 4
  slug: lawcompany-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawcompany/lawcompany-2026-12-08T224030.png
security:
- kind: domain-security
  name: LawCompany Domain Security
  slug: lawcompany-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lawcompany
tags:
- Company
- Legal Tech
- On-Demand
- Real Time Support
- Virtual Assistant
website: https://lawcompany.com
---
