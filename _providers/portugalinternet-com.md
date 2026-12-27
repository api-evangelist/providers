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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/portugalinternet-com/llms/portugalinternet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portugalinternet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/portugalinternet-com/well-known/portugalinternet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portugalinternet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/portugalinternet-com/hosts/portugalinternet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portugalinternet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/portugalinternet-com/vendors/portugalinternet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portugalinternet-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portugalinternet.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portugalinternet.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.portugalinternet.com/en/press
- group: company
  title: ''
  type: Blog
  url: https://www.portugalinternet.com/en/blog
- group: auth
  href: https://artifacts.apis.io/portugalinternet-com/security/portugalinternet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portugalinternet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portugalinternet.com/
coverage:
  checked: '2026-11-21'
  detail: No public API documentation or machine‑readable contract was found for Portugal Internet.
  evidence:
  - status: 404
    url: https://api.portugalinternet.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-21'
description: Portugal Internet provides portable WiFi hotspot rentals, eSIMs, and data SIM cards for travelers in Portugal. Customers can order a pocket WiFi device delivered to their hotel, airport or pickup point, or receive an eSIM instantly via email. The service offers unlimited data, 4G/5G coverage across 99.9% of the country, no roaming charges, and flexible plans ranging from 2 days to a year. With multilingual support and a 4.9/5 rating from over 1,100 reviews, it aims to keep visitors connected throughout their trip.
image: https://www.portugalinternet.com/images/og-default.jpg
layout: provider
modified: '2026-11-21'
name: Portugal Internet
nav: Providers
network: true
overview: 'Portugal Internet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wi-Fi, eSIM, Travel, and Portugal.


  Portugal Internet''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - portugal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portugal Internet Domain Security
  slug: portugalinternet-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: portugalinternet-com
tags:
- Company
- Wi-Fi
- eSIM
- Travel
- Portugal
- Rentals
website: https://portugalinternet.com/
---
