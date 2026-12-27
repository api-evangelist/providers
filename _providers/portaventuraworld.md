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
  href: https://artifacts.apis.io/portaventuraworld/vendors/portaventuraworld-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portaventuraworld-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portaventuraworld.com/en/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.portaventuraworld.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.portaventuraworld.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.portaventuraworld.com
- group: other
  href: https://artifacts.apis.io/portaventuraworld/hosts/portaventuraworld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portaventuraworld-hosts.yml
- group: auth
  href: https://artifacts.apis.io/portaventuraworld/security/portaventuraworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portaventuraworld-domain-security.yml
coverage:
  checked: '2026-12-14'
  detail: The company operates theme parks and provides no public API.
  evidence:
  - status: 200
    url: https://www.portaventuraworld.com
  reason: not-a-software-company
  state: none
created: '2026-12-14'
description: Portaventuraworld operates the PortAventura World theme park resort in Spain, offering a range of amusement attractions, hotels, and entertainment experiences. The company provides visitor information, ticketing options, and promotional offers through its public website, but does not expose a public API for developers. This profile reflects the company’s identity and online presence as of 2026.
layout: provider
modified: '2026-12-14'
name: Portaventuraworld
nav: Providers
network: true
overview: 'Portaventuraworld is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Theme Park, Tourism, Entertainment, and Spain.


  Portaventuraworld''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portaventuraworld Domain Security
  slug: portaventuraworld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portaventuraworld
tags:
- Company
- Theme Park
- Tourism
- Entertainment
- Spain
website: https://www.portaventuraworld.com
---
