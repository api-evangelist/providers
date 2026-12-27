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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bakool/well-known/bakool-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bakool-www-security.txt
- group: auth
  href: https://artifacts.apis.io/bakool/security/bakool-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bakool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bakool/well-known/bakool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bakool-security.txt
- group: auth
  href: https://artifacts.apis.io/bakool/well-known/bakool-bakool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bakool-bakool-security.txt
- group: agent
  href: https://artifacts.apis.io/bakool/well-known/bakool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bakool-well-known.yml
- group: other
  href: https://artifacts.apis.io/bakool/hosts/bakool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bakool-hosts.yml
- group: other
  href: https://artifacts.apis.io/bakool/vendors/bakool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bakool-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bakool.id/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://bakool.id/press
- group: auth
  href: https://artifacts.apis.io/bakool/security/bakool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bakool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bakool/security/bakool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bakool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bakool.id
coverage:
  checked: '2026-12-10'
  detail: Bakool's public website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://bakool.id
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Bakool is an Indonesian group‑buying platform that connects households in secondary cities with community purchasing agents to make fresh groceries more affordable and accessible. By aggregating demand, Bakool secures better prices from producers and streamlines distribution, helping consumers obtain fresh produce, dairy, and other essentials at lower cost while supporting local farmers and reducing food waste.
image: https://bakool.id/assets/brand/og-en.png
layout: provider
modified: '2026-12-10'
name: Bakool
nav: Providers
network: true
overview: Bakool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Group Buying, Fresh Produce, Indonesia, and AgTech.
random_paper: 32
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 9.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bakool Domain Security
  slug: bakool-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Bakool Vulnerability Disclosure
  slug: bakool-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bakool
tags:
- Company
- Group Buying
- Fresh Produce
- Indonesia
- AgTech
website: https://www.bakool.id
---
