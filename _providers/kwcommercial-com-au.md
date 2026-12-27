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
- group: agent
  href: https://artifacts.apis.io/kwcommercial-com-au/llms/kwcommercial-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kwcommercial-com-au-llms.txt
- group: other
  href: https://artifacts.apis.io/kwcommercial-com-au/hosts/kwcommercial-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kwcommercial-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/kwcommercial-com-au/vendors/kwcommercial-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kwcommercial-com-au-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kwcommercial-com-au/security/kwcommercial-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kwcommercial-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kwcommercial.com.au/
- group: company
  title: ''
  type: Blog
  url: https://www.kwcommercial.com.au/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kwcommercial.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kwcommercial.com.au/terms
coverage:
  checked: '2026-11-14'
  detail: Provider website returns HTML rendered by JavaScript, preventing machine‑readable discovery of API specifications.
  evidence:
  - status: 200
    url: https://www.kwcommercial.com.au/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: KW Commercial is an Australian supplier of commercial kitchen equipment, offering a wide range of products such as fridges, ovens, coffee machines and furniture for cafés, restaurants, bakeries, hotels and aged‑care facilities. The company provides online browsing, AI‑assisted product search and a quote system, serving the hospitality sector across Australia.
layout: provider
modified: '2026-11-14'
name: KW Commercial
nav: Providers
network: true
overview: 'KW Commercial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Kitchen, Equipment, Australia, Hospitality, and Supplier.


  KW Commercial''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 8.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/kwcommercial-com-au/kwcommercial-com-au-2026-12-08T223649.png
security:
- kind: domain-security
  name: KW Commercial Domain Security
  slug: kwcommercial-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kwcommercial-com-au
tags:
- Kitchen
- Equipment
- Australia
- Hospitality
- Supplier
website: https://www.kwcommercial.com.au/
---
