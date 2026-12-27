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
- description: Spatial intelligence platform API (documentation site)
  name: GridRaster API
  slug: gridraster-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/gridraster/hosts/gridraster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridraster-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gridraster.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gridraster.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://gridraster.com/news/agentic-ais-governance-test-for-global-supply-chains/
- group: auth
  href: https://artifacts.apis.io/gridraster/security/gridraster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridraster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridraster.com
coverage:
  checked: '2026-12-02'
  detail: Main site loads content via JavaScript, no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://gridraster.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GridRaster provides a spatial intelligence platform that enables automation, robotics, inspection, maintenance, active task assistance, and training simulation across aerospace, defense, transportation, manufacturing, and energy sectors. The company leverages AI, computer graphics, and cloud computing to deliver mixed reality solutions, with offices in Mountain View, CA and Bengaluru, India.
layout: provider
modified: '2026-12-02'
name: GridRaster
nav: Providers
network: true
overview: GridRaster is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spatial Intelligence, Automation, Robotics, and Mixed Reality.
random_paper: 39
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridraster/gridraster-2026-12-08T213321.png
security:
- kind: domain-security
  name: GridRaster Domain Security
  slug: gridraster-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gridraster
tags:
- Company
- Spatial Intelligence
- Automation
- Robotics
- Mixed Reality
website: https://gridraster.com
---
