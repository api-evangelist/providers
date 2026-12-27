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
- description: Robotics automation API (no public documentation found)
  name: Renatus Robotics API
  slug: renatus-robotics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/renatusroboticsinc/hosts/renatusroboticsinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renatusroboticsinc-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.renatus-robotics.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.renatus-robotics.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renatus-robotics
- group: auth
  href: https://artifacts.apis.io/renatusroboticsinc/security/renatusroboticsinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renatusroboticsinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renatus-robotics.com
coverage:
  checked: '2026-12-24'
  detail: No OpenAPI spec found at standard endpoints and docs are not machine‑readable.
  evidence:
  - status: 0
    url: https://api.renatus-robotics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Renatus Robotics develops automated warehouse systems that integrate state‑of‑the‑art robotics, AI, and deep‑learning technologies to provide a one‑stop packaging solution. Their solutions combine advanced sensors and fast transshipment capabilities, enabling efficient loading, unloading, and handling of containers within seconds. The company positions itself as a leader in modern warehouse automation, offering scalable, intelligent systems for logistics operations.
image: https://www.renatus-robotics.com/wp-content/uploads/2022/11/ogp.png
layout: provider
modified: '2026-12-20'
name: Renatus Robotics
nav: Providers
network: true
overview: 'Renatus Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Warehouse, and Artificial Intelligence.


  Renatus Robotics'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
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
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renatus Robotics Domain Security
  slug: renatusroboticsinc-domain-security
  summary_line: TLSv1.3
slug: renatusroboticsinc
tags:
- Company
- Robotics
- Automation
- Warehouse
- Artificial Intelligence
website: https://renatus-robotics.com
---
