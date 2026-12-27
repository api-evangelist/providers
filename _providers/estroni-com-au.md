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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/estroni-com-au/llms/estroni-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estroni-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/estroni-com-au/well-known/estroni-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estroni-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/estroni-com-au/hosts/estroni-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/estroni-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/estroni-com-au/vendors/estroni-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/estroni-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estroni.com.au/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estroni.com.au/pages/privacy-policy-1
- group: auth
  href: https://artifacts.apis.io/estroni-com-au/security/estroni-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estroni-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estroni.com.au/
coverage:
  checked: '2026-11-07'
  detail: The storefront site is a Shopify storefront with JavaScript‑rendered pages and no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://estroni.com.au/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Naturally odour-free, sweat-optimised merino wool activewear made in Australia. 95% merino with 5% elastane — comfort, breathability and chemical-free performance from wool's natural properties, no synthetic finishes or PFAS treatments.
image: https://cdn.shopify.com/s/files/1/2143/8697/files/black-merino-leggings-front-view.jpg?v=1771296645&width=1200
layout: provider
modified: '2026-11-07'
name: Estroni
nav: Providers
network: true
overview: Estroni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Activewear, Merino, Sustainable, and Australia.
random_paper: 35
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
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
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/estroni-com-au/estroni-com-au-2026-12-08T204255.png
security:
- kind: domain-security
  name: Estroni Domain Security
  slug: estroni-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: estroni-com-au
tags:
- Company
- Activewear
- Merino
- Sustainable
- Australia
website: https://estroni.com.au/
---
