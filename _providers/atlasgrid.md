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
  href: https://artifacts.apis.io/atlasgrid/hosts/atlasgrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlasgrid-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlasgrid/vendors/atlasgrid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlasgrid-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlasgrid.ai/
- group: auth
  href: https://artifacts.apis.io/atlasgrid/security/atlasgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlasgrid-domain-security.yml
- group: other
  title: ''
  type: X
  url: https://x.com/AtlasGridAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atlasgrid-ai
created: '2026-12-09'
description: AtlasGrid is a San Francisco startup, founded in 2025 and backed by Y Combinator (Fall 2025 batch), whose product automatically builds a visual graph of a mobile app's UI and displays analytics directly on its screens. AI-powered agents continuously analyze mobile apps to gather design insights and surface growth opportunities and actionable product improvements. Its site tagline is "Your data in context"; it is in early access and publishes no public API or developer documentation.
image: https://atlasgrid.ai/atlasGrid-Opengraph.png?v=3
layout: provider
modified: '2026-12-09'
name: AtlasGrid
nav: Providers
network: true
overview: AtlasGrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Analytics, Product Analytics, Artificial Intelligence, and AI Agents.
plans:
- name: AtlasGrid Plans Pricing
  plan_count: 0
  slug: atlasgrid-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: AtlasGrid Rate Limits
  slug: atlasgrid-rate-limits
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AtlasGrid Domain Security
  slug: atlasgrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlasgrid
tags:
- Company
- Mobile Analytics
- Product Analytics
- Artificial Intelligence
- AI Agents
- Mobile App
- UX Design
- Y Combinator
website: https://www.atlasgrid.ai/
---
