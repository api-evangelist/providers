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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/vivica-co/well-known/vivica-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vivica-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/vivica-co/hosts/vivica-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vivica-co-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://vivica.co.za/blog/
- group: auth
  href: https://artifacts.apis.io/vivica-co/security/vivica-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivica-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vivica.co.za
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://vivica.co.za
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Vivica Co is a holding company that sees beyond and identifies, evolves and amplifies dynamic businesses that can change the world. Tech‑inspired and future‑focused, it harnesses innovative technology and human intuition to drive growth across sectors. Based in South Africa, Vivica focuses on digital transformation, strategic consulting, and investment in emerging tech ventures, aiming to empower enterprises and foster sustainable innovation worldwide.
layout: provider
modified: '2026-12-14'
name: Vivica Co
nav: Providers
network: true
overview: 'Vivica Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Holding Company, Digital Transformation, Consulting, and Investment.


  Vivica Co''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.5
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vivica Co Domain Security
  slug: vivica-co-domain-security
  summary_line: TLSv1.3
slug: vivica-co
tags:
- Company
- Holding Company
- Digital Transformation
- Consulting
- Investment
website: https://vivica.co.za
---
