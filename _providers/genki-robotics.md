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
- group: build
  href: https://artifacts.apis.io/genki-robotics/packages/genki-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/genki-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/genki-robotics/packages/genki-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/genki-robotics-packages.yml
- group: other
  href: https://artifacts.apis.io/genki-robotics/hosts/genki-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genki-robotics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/genki-robotics/security/genki-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genki-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genki.com
coverage:
  checked: '2026-12-22'
  detail: OpenAPI spec not reachable at https://api.genki.com/openapi.json
  evidence:
  - status: network_error
    url: https://api.genki.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Genki Robotics develops advanced humanoid robots that combine intelligence, dexterity, and resilience to address critical challenges in public safety, urban maintenance, and mission‑driven environments. Founded by pioneers in physical AI, the company aims to accelerate integration of intelligent humanoids into society, augmenting human capability and shaping the future of work and service. The name Genki, derived from Japanese, embodies vitality, energy, and a spirit of well‑being, reflecting its mission to create robots that uplift and empower humanity.
layout: provider
modified: '2026-12-02'
name: Genki Robotics
nav: Providers
network: true
overview: Genki Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Artificial Intelligence, Humanoid, and Public Safety.
random_paper: 0
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genki-robotics/genki-robotics-2026-12-08T211658.png
security:
- kind: domain-security
  name: Genki Robotics Domain Security
  slug: genki-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genki-robotics
tags:
- Company
- Robotics
- Artificial Intelligence
- Humanoid
- Public Safety
website: https://genki.com
---
