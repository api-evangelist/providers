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
  href: https://artifacts.apis.io/eris-biotech/hosts/eris-biotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eris-biotech-hosts.yml
- group: other
  href: https://artifacts.apis.io/eris-biotech/vendors/eris-biotech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eris-biotech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eris-biotech/security/eris-biotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eris-biotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.erisbio.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eris-biotech
created: '2026-12-15'
description: Eris Biotech is a Y Combinator-backed cancer immunotherapy company developing small molecules that reawaken the immune system to fight cancer. It says it has identified a pathway that blocks tumor immune evasion and developed a first-in-class, orally administered small-molecule inhibitor that does not rely on a protein target, making it eligible for a larger patient population. Its website (erisbio.com) is a single page and publishes no developer API, documentation or developer portal.
image: https://images.squarespace-cdn.com/content/v1/68b35d62da864717d23a699f/f6fe11ea-4879-4428-bbd9-76421be305cc/Logo+with+Text+black.png
layout: provider
modified: '2026-12-15'
name: Eris Biotech
nav: Providers
network: true
overview: Eris Biotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Immunotherapy, and Small Molecule.
random_paper: 14
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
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
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eris Biotech Domain Security
  slug: eris-biotech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eris-biotech
tags:
- Company
- Biotechnology
- Oncology
- Immunotherapy
- Small Molecule
- Drug Discovery
- Y Combinator
website: https://www.erisbio.com/
---
