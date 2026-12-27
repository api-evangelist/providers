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
  href: https://artifacts.apis.io/arcimus/hosts/arcimus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcimus-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcimus/vendors/arcimus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcimus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcimus/security/arcimus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcimus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcimus.com/
- group: start
  title: ''
  type: Login
  url: https://app.arcimus.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arcimus
created: '2026-12-09'
description: 'Arcimus is a New York City based, Y Combinator backed company that gives recruiting teams "engineering intuition": a technical founder sources and filters engineering candidates using real engineering judgment instead of resumes or keyword filters, defines what a great engineer means for a specific team and codebase, and introduces matching candidates to the customer''s recruiting team. The company earlier launched on YC as an AI-assisted insurance premium audit service before its current recruiting focus. Arcimus publishes no public API, developer documentation or machine-readable contracts; its web application at app.arcimus.com is a login-gated customer app.'
image: https://www.arcimus.com/Adobe%20Express%20-%20file%20(5).png
layout: provider
modified: '2026-12-09'
name: Arcimus
nav: Providers
network: true
overview: Arcimus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Engineering Talent, and Talent Sourcing.
plans:
- name: Arcimus Plans Pricing
  plan_count: 0
  slug: arcimus-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Arcimus Rate Limits
  slug: arcimus-rate-limits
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
    artifact_dirs: 10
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
  name: Arcimus Domain Security
  slug: arcimus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: arcimus
tags:
- Company
- Recruiting
- Hiring
- Engineering Talent
- Talent Sourcing
- Y Combinator
website: https://www.arcimus.com/
---
