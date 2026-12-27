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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Ofload's digital supply chain platform. Documentation is available at the company website but no machine‑readable contract was found.
  name: Ofload API
  slug: ofload-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ofload/llms/ofload-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ofload-llms.txt
- group: agent
  href: https://artifacts.apis.io/ofload/well-known/ofload-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ofload-well-known.yml
- group: other
  href: https://artifacts.apis.io/ofload/hosts/ofload-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ofload-hosts.yml
- group: other
  href: https://artifacts.apis.io/ofload/vendors/ofload-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ofload-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofload.com.au/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ofload.com.au/news
- group: start
  title: ''
  type: Login
  url: https://app.ofload.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.ofload.com.au/blog/ofload-and-brisbane-transport
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ofload
- group: auth
  href: https://artifacts.apis.io/ofload/security/ofload-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofload-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ofload.com.au
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL or other contract found after probing known hosts.
  evidence:
  - status: 0
    url: https://api.ofload.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Ofload provides innovative digital supply chain solutions for Australian freight logistics, helping businesses optimize routes, track shipments, and improve efficiency through a smart SaaS platform that integrates with carriers, warehouses, and ERP systems. Their services focus on real-time visibility, automated documentation, and data-driven insights to keep supply chains moving forward.
image: https://cdn.prod.website-files.com/6666c2c7e0cee4bd1450f5c2/6699a883f34019c0dc282448_preview-image-homepage.webp
layout: provider
modified: '2026-12-17'
name: Ofload
nav: Providers
network: true
overview: 'Ofload is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Supply Chain, Software-as-a-Service, and Australia.


  Ofload''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 11.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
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
  previous_composite: 11.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ofload Domain Security
  slug: ofload-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ofload
tags:
- Logistics
- Freight
- Supply Chain
- Software-as-a-Service
- Australia
website: https://www.ofload.com.au
---
