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
- description: Developers guide for Kerf offering API access via MCP (currently gated) and documentation of available endpoints.
  name: Kerf API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kerf-au/llms/kerf-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kerf-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/kerf-au/well-known/kerf-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kerf-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/kerf-au/hosts/kerf-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kerf-au-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kerf.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kerf.au/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://kerf.au/guides
- group: company
  title: ''
  type: Blog
  url: https://kerf.au/blog
- group: auth
  href: https://artifacts.apis.io/kerf-au/security/kerf-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kerf-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kerf.au/
coverage:
  checked: '2026-11-13'
  detail: MCP endpoint https://kerf.au/mcp requires OAuth sign‑in, blocking public API access.
  evidence:
  - status: 401
    url: https://kerf.au/mcp
  reason: auth-required
  state: gated
created: '2026-11-13'
description: Kerf provides on-demand precision water‑jet cutting services across Australia. Customers upload design files (DXF, DWG, SVG, AI, PDF, STEP, IGES, EPS) and receive instant quotes, with no minimum order size. The service cuts aluminium, stainless steel, mild steel, brass and copper up to 150 mm thick, ships nationwide, and ensures designs remain the customer’s intellectual property. The platform offers a quick online workflow, detailed material guides, and a blog covering fabrication tips.
image: https://kerf.au/assets/quote-demo-poster.jpg
layout: provider
modified: '2026-11-13'
name: Kerf
nav: Providers
network: true
overview: 'Kerf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Waterjet, Manufacturing, Australia, On-Demand, and Cutting.


  Kerf''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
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
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kerf-au/kerf-au-2026-12-08T222630.png
security:
- kind: domain-security
  name: Kerf Domain Security
  slug: kerf-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kerf-au
tags:
- Waterjet
- Manufacturing
- Australia
- On-Demand
- Cutting
website: https://kerf.au/
---
