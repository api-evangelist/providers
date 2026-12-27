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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/searcherlite-com/plans/searcherlite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searcherlite-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/searcherlite-com/well-known/searcherlite-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searcherlite-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/searcherlite-com/hosts/searcherlite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searcherlite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/searcherlite-com/vendors/searcherlite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searcherlite-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://searcherlite.com/auth/login
- group: auth
  href: https://artifacts.apis.io/searcherlite-com/security/searcherlite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searcherlite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searcherlite.com/
- group: docs
  title: ''
  type: APIReference
  url: https://searcherlite.com/api/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://searcherlite.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searcherlite.com/privacy
coverage:
  checked: '2026-11-24'
  detail: Searcherlite.com provides a web UI only and no public API documentation or contracts were found.
  evidence:
  - status: 0
    url: https://api.searcherlite.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: SearcherLite provides a pay‑per‑search SEO platform that lets users access keyword data, domain analysis, backlink profiles and AI‑driven visibility insights without a monthly subscription. Users purchase credits and pay per search, with tools available directly in the web app or via integrations with Claude and ChatGPT. The service includes keyword overviews, SERP features, related keywords, suggestions, questions, bulk metrics, and AI citation tracking, all priced transparently before each lookup.
image: https://searcher-lite-3in4ln6j3-locomedia.vercel.app/og.png
layout: provider
modified: '2026-11-23'
name: Searcherlite
nav: Providers
network: true
overview: 'Searcherlite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Pay-per-search, Keyword Research, Backlink Analysis, and AI Integration.


  Searcherlite''s developer surface includes API reference, pricing, and 8 more developer resources.'
plans:
- name: Searcherlite Plans Pricing
  plan_count: 4
  slug: searcherlite-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Searcherlite Domain Security
  slug: searcherlite-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: searcherlite-com
tags:
- SEO
- Pay-per-search
- Keyword Research
- Backlink Analysis
- AI Integration
website: https://searcherlite.com/
---
