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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/elessar/hosts/elessar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elessar-hosts.yml
- group: auth
  href: https://artifacts.apis.io/elessar/security/elessar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elessar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getelessar.com/
created: '2026-12-15'
description: 'Elessar is a Y Combinator Summer 2022 company building AI-powered engineering productivity tools. According to its Y Combinator profile, Elessar boosts engineering productivity by integrating with a team''s existing ecosystem of tools: it generates changelogs, streamlines team communications, and provides AI-powered reporting for engineers and managers. Founded by Utkarsh Tandon and based in San Francisco. Its website, getelessar.com, did not serve any pages when checked on 2026-12-15, and no public API, developer documentation or pricing has been found.'
image: https://bookface-images.s3.us-west-2.amazonaws.com/logos/766a39a3880fbddc026c49c5aa3fcd6fa43765f9.png
layout: provider
modified: '2026-12-15'
name: Elessar
nav: Providers
network: true
overview: Elessar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Productivity, Engineering Management, and Changelog.
plans:
- name: Elessar Plans Pricing
  plan_count: 0
  slug: elessar-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Elessar Rate Limits
  slug: elessar-rate-limits
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 15.1
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elessar Domain Security
  slug: elessar-domain-security
  summary_line: no transport/DNS hardening detected
slug: elessar
tags:
- Company
- Artificial Intelligence
- Developer Productivity
- Engineering Management
- Changelog
- Reporting
- Y Combinator
website: https://www.getelessar.com/
---
