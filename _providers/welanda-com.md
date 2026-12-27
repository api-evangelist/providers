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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/welanda-com/llms/welanda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welanda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/welanda-com/well-known/welanda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/welanda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/welanda-com/hosts/welanda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/welanda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/welanda-com/vendors/welanda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/welanda-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welanda.com/nb/vilkar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welanda.com/de/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://welanda.com/de/blog
- group: auth
  href: https://artifacts.apis.io/welanda-com/security/welanda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welanda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welanda.com/
coverage:
  checked: '2026-11-28'
  detail: The provider's site offers only a storefront with no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://welanda.com/de
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WELANDA is a premium provider of metal snus cases and nicotine pouch tins, offering laser‑engraved, CNC‑milled aluminum containers customizable for ZYN, snus, and nicopods. Based in Germany, the company emphasizes high‑quality craftsmanship, personalization options, and fast European shipping, catering to lifestyle and business‑class users.
image: https://welanda.com/og-home.jpg
layout: provider
modified: '2026-11-28'
name: WELANDA
nav: Providers
network: true
overview: 'WELANDA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Snus Cases, Nicotine Pouch Accessories, Personalized Metal Containers, and Laser Engraving.


  WELANDA''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WELANDA Domain Security
  slug: welanda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: welanda-com
tags:
- Snus Cases
- Nicotine Pouch Accessories
- Personalized Metal Containers
- Laser Engraving
website: https://welanda.com/
---
