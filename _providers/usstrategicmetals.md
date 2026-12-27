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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: US Strategic Metals provides information about its critical minerals processing business but does not expose a public API.
  name: US Strategic Metals API
  slug: us-strategic-metals-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/usstrategicmetals/well-known/usstrategicmetals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usstrategicmetals-well-known.yml
- group: other
  href: https://artifacts.apis.io/usstrategicmetals/hosts/usstrategicmetals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usstrategicmetals-hosts.yml
- group: other
  href: https://artifacts.apis.io/usstrategicmetals/vendors/usstrategicmetals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usstrategicmetals-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.usstrategicmetals.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.usstrategicmetals.com/leadership/
- group: auth
  href: https://artifacts.apis.io/usstrategicmetals/security/usstrategicmetals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usstrategicmetals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usstrategicmetals.com
coverage:
  checked: '2026-12-14'
  detail: The company website provides no developer portal or API documentation, and no public API endpoints are found.
  evidence:
  - status: 200
    url: https://www.usstrategicmetals.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: US Strategic Metals is a vertically integrated, multi‑metallic critical minerals platform that refines critical minerals into strategic materials for U.S. defense and technology needs. It operates a commercial‑scale, fully permitted processing hub in St. Louis to reduce reliance on foreign suppliers and strengthen national security supply chains.
image: https://www.usstrategicmetals.com/wp-content/uploads/2024/06/PR_logo-ussm.jpg
layout: provider
modified: '2026-12-14'
name: US Strategic Metals
nav: Providers
network: true
overview: US Strategic Metals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Critical Minerals, Strategic Materials, Defense Supply Chain, and Mineral Processing.
random_paper: 4
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.16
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: US Strategic Metals Domain Security
  slug: usstrategicmetals-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: usstrategicmetals
tags:
- Critical Minerals
- Strategic Materials
- Defense Supply Chain
- Mineral Processing
website: https://www.usstrategicmetals.com
---
