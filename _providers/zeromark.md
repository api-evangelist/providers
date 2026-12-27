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
- group: company
  title: ''
  type: Blog
  url: https://www.zeromark.com/news
- group: auth
  href: https://artifacts.apis.io/zeromark/security/zeromark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeromark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeromark.com
- group: company
  title: ''
  type: About
  url: https://zeromark.com/about
- group: other
  title: ''
  type: Products
  url: https://zeromark.com/products
- group: company
  title: ''
  type: News
  url: https://zeromark.com/news
- group: company
  title: ''
  type: Careers
  url: https://zeromark.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://zeromark.com/contact
created: '2026-07-17'
description: ZeroMark is a defense-technology company building an AI-powered targeting system for counter-drone (counter-UAS) defense. Its bolt-on hardware and software components attach to existing weapons, platforms, and sensing systems to detect, track, and neutralize small drone threats in milliseconds while minimizing collateral damage. The product line spans Apex (AI aim-assist for shoulder-mounted rifles), Vanguard (a precision system for turret-mounted and vehicle platforms effective against Group 1-3 drones), and Nexus (a command-and-control software layer that integrates deployments into shared targeting and battlespace-awareness environments). ZeroMark was surfaced as a portfolio company of a16z and added to the API Evangelist network. As of this enrichment pass the company publishes no public API, SDK, developer documentation, or open-source presence; its Nexus C2 integration is delivered through defense procurement rather than a public developer program.
image: https://zeromark.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: ZeroMark
nav: Providers
network: true
overview: 'ZeroMark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Counter-Drone, Counter-UAS, and Artificial Intelligence.


  ZeroMark''s developer surface includes engineering blog, product news, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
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
screenshot: https://apis.io/screenshots/zeromark/zeromark-2026-10-11T200137.png
security:
- kind: domain-security
  name: ZeroMark Domain Security
  slug: zeromark-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zeromark
tags:
- Company
- Defense
- Counter-Drone
- Counter-UAS
- Artificial Intelligence
- Targeting
- Command and Control
- Aerospace and Defense
- Hardware
website: https://zeromark.com
---
