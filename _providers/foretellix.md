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
- description: Foretellix toolchain overview page
  name: Foretify Toolchain
  slug: foretify-toolchain
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/foretellix/hosts/foretellix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foretellix-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.foretellix.com/news/
- group: auth
  href: https://artifacts.apis.io/foretellix/security/foretellix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foretellix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foretellix.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.foretellix.com/foretify-toolchain-overview/
- group: company
  title: ''
  type: Blog
  url: https://www.foretellix.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foretellix.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foretellix.com/privacy-policy/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.foretellix.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Foretellix provides a physical AI toolchain for autonomous vehicle and robotics development, offering simulation, verification, and validation services. Their platform supports ADAS, autonomous mining, trucking, and AI training, helping manufacturers ensure safety and compliance through scenario-based testing and data-driven analysis.
image: https://www.foretellix.com/wp-content/uploads/2023/08/ForetellixTaglineFullcolor.jpg
layout: provider
modified: '2026-12-01'
name: Foretellix
nav: Providers
network: true
overview: 'Foretellix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Simulation, Verification, and Validation.


  Foretellix''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foretellix/foretellix-2026-12-08T210431.png
security:
- kind: domain-security
  name: Foretellix Domain Security
  slug: foretellix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foretellix
tags:
- Company
- Autonomous Vehicles
- Simulation
- Verification
- Validation
- Artificial Intelligence
website: https://www.foretellix.com
---
