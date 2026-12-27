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
- group: auth
  href: https://artifacts.apis.io/university-of-salzburg/well-known/university-of-salzburg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-salzburg-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-salzburg/well-known/university-of-salzburg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-salzburg-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-salzburg/hosts/university-of-salzburg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-salzburg-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZGIS
- group: auth
  href: https://artifacts.apis.io/university-of-salzburg/security/university-of-salzburg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-salzburg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plus.ac.at
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.zgis.at
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: The University of Salzburg is a public university in Austria, offering a wide range of academic programs across six faculties, including natural sciences, humanities, law, and business. It conducts extensive research, provides extensive student services, and engages in international collaborations. The university’s website (plus.ac.at) presents information about study programs, research initiatives, campus life, and support services, reflecting its role as a major educational and research institution in the region.
image: https://www.plus.ac.at/wp-content/uploads/2022/12/logo-quadrat.jpg
layout: provider
modified: '2026-10-28'
name: University of Salzburg
nav: Providers
network: true
overview: University of Salzburg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Research, Austria, and University.
random_paper: 19
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 18.4
      score: 6.7
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 9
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
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-salzburg/university-of-salzburg-2026-11-03T145451.png
security:
- kind: domain-security
  name: University of Salzburg Domain Security
  slug: university-of-salzburg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: university-of-salzburg
tags:
- Company
- Education
- Research
- Austria
- University
website: https://www.plus.ac.at
---
