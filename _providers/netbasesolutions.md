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
  href: https://artifacts.apis.io/netbasesolutions/hosts/netbasesolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netbasesolutions-hosts.yml
- group: auth
  href: https://artifacts.apis.io/netbasesolutions/security/netbasesolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netbasesolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netbasesolutions.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://netbasesolutions.com
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Netbase Solutions is an Australian Microsoft 365 consulting and managed services provider founded in 2010. They help businesses migrate, adopt, and optimize Microsoft 365 and Dynamics 365 solutions, offering consulting, migration, training, and ongoing support. Their services include Office 365 migration, data migration, professional services, and tech library resources, targeting enterprises across Queensland and nationally.
image: https://netbasesolutions.com/wp-content/uploads/2021/07/USC-Moreton-Bay_2_full-width_dae9d742f19b6d4d8e59504c1a71c1db.jpg
layout: provider
modified: '2026-12-16'
name: Netbasesolutions
nav: Providers
network: true
overview: Netbasesolutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Managed IT Services, Microsoft 365, Tech Solutions, and Professional Services.
random_paper: 26
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.88
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Netbasesolutions Domain Security
  slug: netbasesolutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: netbasesolutions
tags:
- Managed IT Services
- Microsoft 365
- Tech Solutions
- Professional Services
website: https://netbasesolutions.com
---
