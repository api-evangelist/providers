---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for ImmoStage AI virtual home staging platform
  name: ImmoStage API
  slug: immostage-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/immostage-ai/plans/immostage-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/immostage-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/immostage-ai/llms/immostage-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immostage-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/immostage-ai/well-known/immostage-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immostage-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/immostage-ai/hosts/immostage-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immostage-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/immostage-ai/vendors/immostage-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immostage-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.immostage.ai/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.immostage.ai/login/
- group: auth
  href: https://artifacts.apis.io/immostage-ai/security/immostage-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immostage-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immostage.ai/
coverage:
  checked: '2026-11-12'
  detail: MCP host mcp.immostage.ai returned HTML pages for openapi.json and related paths, providing no OpenAPI spec.
  evidence:
  - status: 200
    url: https://mcp.immostage.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: ImmoStage AI provides an AI‑powered virtual home staging platform for real‑estate professionals. The service automatically generates furnished room images, video fly‑throughs, and PDF listings from empty‑room photos, eliminating the need for human designers. It supports UK and European markets, complies with GDPR, and hosts its servers in Germany. Pricing starts at €29 per listing or a subscription model, with integrations for Rightmove, Zoopla, and OnTheMarket. The company, Alpine Digital Solutions Ltd, is based in London and offers tools for agents, floor‑plan creation, and virtual staging via a web portal.
image: https://www.immostage.ai/opengraph-image?bb296e1c40f6fe8d
layout: provider
modified: '2026-11-12'
name: Immostage AI
nav: Providers
network: true
overview: 'Immostage AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Virtual Staging, Real Estate, AI Software, Listing Tools, and Photo Staging.


  Immostage AI''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Immostage AI Plans Pricing
  plan_count: 4
  slug: immostage-ai-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immostage-ai/immostage-ai-2026-12-08T220149.png
security:
- kind: domain-security
  name: Immostage AI Domain Security
  slug: immostage-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: immostage-ai
tags:
- Virtual Staging
- Real Estate
- AI Software
- Listing Tools
- Photo Staging
website: https://immostage.ai/
---
