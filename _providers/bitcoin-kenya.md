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
  href: https://artifacts.apis.io/bitcoin-kenya/hosts/bitcoin-kenya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitcoin-kenya-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitcoin-kenya/vendors/bitcoin-kenya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitcoin-kenya-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitcoin
- group: auth
  href: https://artifacts.apis.io/bitcoin-kenya/security/bitcoin-kenya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitcoin-kenya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitcoin.co.ke/
coverage:
  checked: '2026-11-16'
  detail: The website provides information and education but does not expose a public developer API.
  evidence:
  - status: 200
    url: https://bitcoin.co.ke/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Bitcoin Kenya is an organization dedicated to promoting Bitcoin adoption in Kenya, offering education, resources, and community support. Their mission focuses on empowering Kenyans with neutral, global money for savings, remittances, cross‑border trade, and fostering new jobs in technology, finance, and energy sectors. The site provides information on Bitcoin basics, its benefits for the African market, and ways to get involved.
image: https://bitcoin.co.ke/images/social/og-index.jpg
layout: provider
modified: '2026-11-16'
name: Bitcoin Kenya
nav: Providers
network: true
overview: Bitcoin Kenya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Kenya, Cryptocurrency, and Financial Inclusion.
random_paper: 5
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.44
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitcoin Kenya Domain Security
  slug: bitcoin-kenya-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bitcoin-kenya
tags:
- Company
- Bitcoin
- Kenya
- Cryptocurrency
- Financial Inclusion
website: https://bitcoin.co.ke/
---
