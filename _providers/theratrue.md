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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/theratrue/hosts/theratrue-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theratrue-hosts.yml
- group: other
  href: https://artifacts.apis.io/theratrue/vendors/theratrue-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theratrue-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.theratrue.com/press
- group: auth
  href: https://artifacts.apis.io/theratrue/security/theratrue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theratrue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theratrue.com/
coverage:
  checked: '2026-12-23'
  detail: The website returns a JavaScript shell and no machine‑readable API specifications were found.
  evidence:
  - status: 200
    url: https://www.theratrue.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-23'
description: TheraTrue is a medical cannabis company focused on improving the lives of patients through science-driven, mission-led products. As a majority Black‑owned business, it emphasizes diversity and innovation, developing clinically informed medical cannabis solutions with significant funding and a medical advisory board of physicians and pharmacists. The company operates in multiple states, prioritizing safety, security, and patient‑first care.
image: http://static1.squarespace.com/static/5f5fe52785a63a6c6e1bdb3f/t/5f6cef19cd0b902d750a62ab/1600974619466/TheraTrue_Logo_Orange-01.png?format=1500w
layout: provider
modified: '2026-12-23'
name: TheraTrue
nav: Providers
network: true
overview: TheraTrue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Cannabis, Healthcare, Patient Solutions, and Diversity.
random_paper: 20
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheraTrue Domain Security
  slug: theratrue-domain-security
  summary_line: TLSv1.3 · HSTS
slug: theratrue
tags:
- Medical Cannabis
- Healthcare
- Patient Solutions
- Diversity
website: https://www.theratrue.com/
---
