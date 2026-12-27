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
  href: https://artifacts.apis.io/ecubelabs/hosts/ecubelabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecubelabs-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ecubelabs.com/support/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecubelabs.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/ecubelabs/security/ecubelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecubelabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecubelabs.com
coverage:
  checked: '2026-11-30'
  detail: No public machine‑readable API specification was found on ecubelabs.com or its subdomains.
  evidence:
  - status: 200
    url: https://www.ecubelabs.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Ecube Labs provides smart waste management solutions, including solar‑powered trash compactors, ultrasonic fill‑level sensors, and a cloud‑based waste analytics platform. Their products help cities and private waste collectors improve collection efficiency, reduce costs, and leverage data for smarter waste operations.
image: https://www.ecubelabs.com/wp-content/uploads/2017/08/Logo-2048-px.png
layout: provider
modified: '2026-11-30'
name: Ecube Labs
nav: Providers
network: true
overview: 'Ecube Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Waste Management, Smart Cities, IoT, Sustainability, and Cleantech.


  Ecube Labs'' developer surface includes support and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: derived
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
  name: Ecube Labs Domain Security
  slug: ecubelabs-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ecubelabs
tags:
- Waste Management
- Smart Cities
- IoT
- Sustainability
- Cleantech
website: https://www.ecubelabs.com
---
