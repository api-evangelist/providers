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
- description: API documented on the Elane product page. No machine-readable contract found.
  name: Elane API
  slug: elane-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/elane/hosts/elane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elane-hosts.yml
- group: auth
  href: https://artifacts.apis.io/elane/security/elane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elane.com
- group: docs
  title: ''
  type: Documentation
  url: https://elane.com/Product.html?_=2
- group: company
  title: ''
  type: About
  url: https://elane.com/About.html?_=2
- group: operate
  title: ''
  type: Contact
  url: https://elane.com/Contact.html?_=2
coverage:
  checked: '2026-12-01'
  detail: Elane's website returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://elane.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Elane (亿海蓝) provides a comprehensive maritime data platform, offering shipping logistics, trade coordination, and financial services. It builds an internet‑based shipping ecosystem, delivering data, software, collaborative transaction tools, and financing solutions to millions of global shipping and related users.
layout: provider
modified: '2026-11-30'
name: Elane
nav: Providers
network: true
overview: 'Elane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Data Platform, Logistics, and Finance.


  Elane''s developer surface includes documentation and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elane Domain Security
  slug: elane-domain-security
  summary_line: TLSv1.2
slug: elane
tags:
- Company
- Maritime
- Data Platform
- Logistics
- Finance
website: https://elane.com
---
