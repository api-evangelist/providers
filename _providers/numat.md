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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/numat/well-known/numat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numat-well-known.yml
- group: other
  href: https://artifacts.apis.io/numat/hosts/numat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numat-hosts.yml
- group: other
  href: https://artifacts.apis.io/numat/vendors/numat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.numat.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.numat.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.numat.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.numat.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/numat/security/numat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.numat.com/
coverage:
  checked: '2026-12-17'
  detail: No public API documented on the website.
  evidence:
  - status: 200
    url: https://www.numat.com/
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Numat Technologies, Inc. develops advanced materials and chemical processes for industrial scale applications, focusing on metal‑organic frameworks and modular chemical production. Founded in 2012 and headquartered in Skokie, Illinois, the company offers platforms and solutions across semiconductor, energy, extreme environments, and chemical protection sectors. It emphasizes sustainability, innovation, and partnership with customers to accelerate industrial efficiency through chemistry.
image: https://www.numat.com/wp-content/uploads/2023/09/numat-home-1024x572.png
layout: provider
modified: '2026-12-17'
name: Numat Technologies, Inc.
nav: Providers
network: true
overview: 'Numat Technologies, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Materials, Chemistry, Industrial, Manufacturing, and MOF.


  Numat Technologies, Inc.''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Numat Technologies, Inc. Domain Security
  slug: numat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: numat
tags:
- Materials
- Chemistry
- Industrial
- Manufacturing
- MOF
website: https://www.numat.com/
---
