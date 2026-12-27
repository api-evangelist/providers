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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/epikfoods/llms/epikfoods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epikfoods-llms.txt
- group: agent
  href: https://artifacts.apis.io/epikfoods/well-known/epikfoods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epikfoods-well-known.yml
- group: other
  href: https://artifacts.apis.io/epikfoods/hosts/epikfoods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epikfoods-hosts.yml
- group: other
  href: https://artifacts.apis.io/epikfoods/vendors/epikfoods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epikfoods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/epikfoods/security/epikfoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epikfoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.epikfoods.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epikfoods.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epikfoods.com/website-privacy-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.epikfoods.com/mcp
  - status: 200
    url: https://www.epikfoods.com
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Epik Foods is a UAE‑based food and beverage company founded in 2017, operating over 100 brands across more than 30 locations. It offers a mix of homegrown favorites, virtual delivery‑only concepts, dine‑in experiences, catering and meal‑plan services. The group emphasizes technological innovation, culinary creativity, and global expansion, recently entering the Saudi market. Its portfolio spans restaurants, cloud kitchens, and retail food products, aiming to set benchmarks for quality and customer satisfaction.
image: https://static.wixstatic.com/media/407358_5b623193e3be4d7abd0bafc9f59a22f3%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/407358_5b623193e3be4d7abd0bafc9f59a22f3%7Emv2.jpg
layout: provider
modified: '2026-12-01'
name: Epik Foods
nav: Providers
network: true
overview: Epik Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Beverages, United Arab Emirates, Restaurant, and Cloud Kitchen.
random_paper: 4
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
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
  name: Epik Foods Domain Security
  slug: epikfoods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: epikfoods
tags:
- Food
- Beverages
- United Arab Emirates
- Restaurant
- Cloud Kitchen
website: https://www.epikfoods.com
---
