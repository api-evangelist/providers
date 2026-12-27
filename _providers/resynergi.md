---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/resynergi/security/resynergi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resynergi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resynergi.com/
- group: company
  title: ''
  type: About
  url: https://resynergi.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://resynergi.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://resynergi.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://resynergi.com/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://resynergi.com/faqs/
- group: agent
  href: https://artifacts.apis.io/resynergi/llms/resynergi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resynergi-llms.txt
- group: build
  href: https://artifacts.apis.io/resynergi/packages/resynergi-packages.yml
  title: ''
  type: Packages
  url: packages/resynergi-packages.yml
- group: commercial
  href: https://artifacts.apis.io/resynergi/plans/resynergi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resynergi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/resynergi/rate-limits/resynergi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/resynergi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/resynergi/conformance/resynergi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resynergi-conformance.yml
coverage:
  checked: '2026-08-26'
  detail: Resynergi sells physical Continuous Microwave Assisted Pyrolysis modules through Lummus Technology, and resynergi.com is an eight-page WordPress marketing site with no developer section at all — the only machine-readable surfaces on the domain are WordPress.com platform defaults (the /wp-json/ REST index and an OAuth-gated MCP adapter at /wp-json/mcp/mcp-oauth-server), while every OpenAPI, GraphQL, llms.txt and agent-card path returns 404 and api./docs./developer.resynergi.com do not resolve.
  evidence:
  - status: 404
    url: https://resynergi.com/openapi.json
  - status: 404
    url: https://resynergi.com/graphql
  - status: 404
    url: https://resynergi.com/llms.txt
  - status: 404
    url: https://resynergi.com/.well-known/agent-card.json
  - status: 0
    url: https://api.resynergi.com/
  - status: 200
    url: https://resynergi.com/wp-json/
  - status: 401
    url: https://resynergi.com/wp-json/mcp/mcp-oauth-server
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Resynergi is an advanced plastic recycling technology company that builds modular Continuous Microwave Assisted Pyrolysis (CMAP) systems, marketed as AMP Modules, which convert hard-to-recycle waste plastics (HDPE, LDPE, polypropylene and polystyrene) into circular pyrolysis oil (PyOil) and other petrochemical feedstocks. Each 440 sq ft module is designed to process roughly 5 tons of plastic waste per day and produce about 1,000 gallons of PyOil per day, and the company claims a conversion roughly twenty times faster than conventional pyrolysis with a large reduction in CO2-equivalent emissions. Founded in 2015 by Jason Tanne and Brian Bauer around microwave pyrolysis research from the University of Minnesota, Resynergi commercializes its modules in partnership with Lummus Technology, which sells the AMP Modules, and also operates plants near the source of waste under a partner model. This is an industrial process-equipment business; it is not a software vendor and publishes
  no developer program, API, SDK or machine-readable API contract.
image: https://resynergi.com/wp-content/uploads/2026/04/cropped-resynergi-colors-logo-ball-192x192.png
layout: provider
modified: '2026-08-26'
name: Resynergi
nav: Providers
network: true
overview: 'Resynergi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advanced Recycling, Plastics, Pyrolysis, and Circular Economy.


  Resynergi''s developer surface includes engineering blog, support, FAQ, and 9 more developer resources.'
plans:
- name: Resynergi Plans Pricing
  plan_count: 0
  slug: resynergi-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Resynergi Rate Limits
  slug: resynergi-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    base: 9.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resynergi/resynergi-2026-09-02T153612.png
security:
- kind: domain-security
  name: Resynergi Domain Security
  slug: resynergi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: resynergi
tags:
- Company
- Advanced Recycling
- Plastics
- Pyrolysis
- Circular Economy
- Sustainability
- Waste Management
- Energy
- Industrial Equipment
- Climate Tech
website: https://resynergi.com/
---
