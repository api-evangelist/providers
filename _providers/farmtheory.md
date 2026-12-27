---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/farmtheory/hosts/farmtheory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmtheory-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmtheory/vendors/farmtheory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmtheory-vendors.yml
- group: auth
  href: https://artifacts.apis.io/farmtheory/security/farmtheory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmtheory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmtheory.in/
- group: company
  title: ''
  type: About
  url: https://farmtheory.in/about.html
- group: operate
  title: ''
  type: Support
  url: https://farmtheory.in/contact.html
coverage:
  checked: '2026-12-16'
  detail: farmtheory.in is a five-page static site for a Bangalore produce supplier linking only About and Contact (mailto hello@farmtheory.in); it serves no openapi.json, llms.txt or sitemap, api.farmtheory.in does not resolve, and no GitHub org, docs host or API page exists.
  evidence:
  - status: 200
    url: https://farmtheory.in/
  - status: 404
    url: https://farmtheory.in/openapi.json
  - status: 404
    url: https://farmtheory.in/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Farmtheory is a Y Combinator-backed produce supplier in Bangalore, India, that buys freeform (cosmetically imperfect but fit to eat) fruit and vegetables directly from farmers at farm-level collection centres, grades and packs them at its own distribution centre, and delivers them on its own fleet to restaurants, cloud kitchens and food processors in under 20 hours, cutting procurement costs. It publishes no public API or developer documentation on its website.
image: https://farmtheory.in/assets/hero-field.webp
layout: provider
modified: '2026-12-16'
name: Farmtheory
nav: Providers
network: true
overview: 'Farmtheory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Food Supply Chain, Produce, and Restaurant.


  Farmtheory''s developer surface includes support and 5 more developer resources.'
plans:
- name: Farmtheory Plans Pricing
  plan_count: 0
  slug: farmtheory-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmtheory Domain Security
  slug: farmtheory-domain-security
  summary_line: TLSv1.3 · DMARC
slug: farmtheory
tags:
- Company
- Agriculture
- Food Supply Chain
- Produce
- Restaurant
- Food Waste
- India
website: https://farmtheory.in/
---
