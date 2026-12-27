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
  href: https://artifacts.apis.io/getvahada-com/llms/getvahada-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvahada-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getvahada-com/well-known/getvahada-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvahada-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvahada-com/hosts/getvahada-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvahada-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvahada-com/vendors/getvahada-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvahada-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getvahada-com/security/getvahada-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvahada-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvahada.com/
coverage:
  checked: '2026-11-10'
  detail: The provider's website https://getvahada.com/ returns HTML but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://getvahada.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Vahada provides a platform that aggregates real-time bar price information and happy hour listings across Turkey. Users can view up-to-date beer, cocktail, and wine prices, discover current happy hour promotions, and compare venues. The service aims to help consumers find affordable drinks and enjoy nightlife with transparent pricing, supporting both locals and tourists seeking the best deals in bars and meyhanes.
image: https://getvahada.com/og-image.svg
layout: provider
modified: '2026-11-10'
name: Vahada
nav: Providers
network: true
overview: Vahada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bar, Pricing, Happy Hour, and Turkey.
random_paper: 17
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 3.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vahada Domain Security
  slug: getvahada-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getvahada-com
tags:
- Company
- Bar
- Pricing
- Happy Hour
- Turkey
website: https://getvahada.com/
---
