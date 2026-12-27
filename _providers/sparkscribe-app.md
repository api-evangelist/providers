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
- group: commercial
  href: https://artifacts.apis.io/sparkscribe-app/plans/sparkscribe-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sparkscribe-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sparkscribe-app/llms/sparkscribe-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkscribe-app-llms.txt
- group: other
  href: https://artifacts.apis.io/sparkscribe-app/hosts/sparkscribe-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkscribe-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkscribe-app/vendors/sparkscribe-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkscribe-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkscribe.app/terms
- group: auth
  title: ''
  type: Security
  url: https://sparkscribe.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkscribe.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sparkscribe.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://sparkscribe.app/blog
- group: auth
  href: https://artifacts.apis.io/sparkscribe-app/security/sparkscribe-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkscribe-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkscribe.app/
coverage:
  checked: '2026-11-25'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.sparkscribe.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sparks Scribe provides NDIS software for independent support workers, offering shift notes, invoicing, client management, and AI assistance. The platform includes a free 14‑day trial, multiple pricing plans, and integrates with Xero and other tools to simplify paperwork for Australian disability support providers.
image: https://sparkscribe.app/assets/og-home.jpg
layout: provider
modified: '2026-11-25'
name: Sparks Scribe
nav: Providers
network: true
overview: 'Sparks Scribe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NDIS, Software, Support Workers, and Australia.


  Sparks Scribe''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Sparks Scribe Plans Pricing
  plan_count: 3
  slug: sparkscribe-app-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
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
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sparks Scribe Domain Security
  slug: sparkscribe-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparkscribe-app
tags:
- Company
- NDIS
- Software
- Support Workers
- Australia
website: https://sparkscribe.app/
---
