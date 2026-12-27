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
- description: Biomes does not expose a public API; its AI integration services are delivered via custom engineering engagements.
  name: Biomes API
  slug: biomes-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/biomes/hosts/biomes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biomes-hosts.yml
- group: other
  href: https://artifacts.apis.io/biomes/vendors/biomes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biomes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/biomes/security/biomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biomes.co/
created: '2026-12-10'
description: Biomes partners with investment firms to embed artificial intelligence across their portfolio companies. Their engineers collaborate closely with client teams to integrate AI solutions that automate routine tasks, enabling staff to focus on high‑leverage activities. By deploying AI in new acquisitions and scaling implementations, Biomes helps firms accelerate operational efficiency and drive innovation throughout the portfolio. Backed by Y Combinator, the company offers expertise in building reliable software and guiding deployments from initial use to broader adoption.
layout: provider
modified: '2026-12-10'
name: Biomes
nav: Providers
network: true
overview: Biomes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Investment, Portfolio, and Automation.
random_paper: 39
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 3.4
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
security:
- kind: domain-security
  name: Biomes Domain Security
  slug: biomes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biomes
tags:
- Company
- Artificial Intelligence
- Investment
- Portfolio
- Automation
website: https://biomes.co/
---
