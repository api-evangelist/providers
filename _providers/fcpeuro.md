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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/fcpeuro/hosts/fcpeuro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fcpeuro-hosts.yml
- group: other
  href: https://artifacts.apis.io/fcpeuro/vendors/fcpeuro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fcpeuro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fcpeuro/security/fcpeuro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fcpeuro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fcpeuro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/fcpeuro
coverage:
  checked: '2026-12-01'
  detail: The provider's website is a retail storefront with no public developer API documented.
  evidence:
  - status: 200
    url: https://www.fcpeuro.com
  reason: tenant-only
  state: none
created: '2026-12-01'
description: Fcpeuro is a fintech company focused on providing digital payment solutions and financial services to businesses in Europe. The company offers APIs for transaction processing, account management, and reporting, aiming to simplify integration for merchants and developers. Further details about its product offerings, pricing, and developer resources are currently limited publicly.
layout: provider
modified: '2026-12-01'
name: Fcpeuro
nav: Providers
network: true
overview: Fcpeuro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 36
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.9
  provenance:
    mcp: unknown
    skills: unknown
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
security:
- kind: domain-security
  name: Fcpeuro Domain Security
  slug: fcpeuro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fcpeuro
tags:
- Company
website: https://equityzen.com/company/fcpeuro
---
