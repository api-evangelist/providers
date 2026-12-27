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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only public API providing Antalya service data such as categories, verified professionals and price ranges.
  name: BOZFIX Developer API v1
  slug: bozfix-developer-api-v1
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bozfix-com/llms/bozfix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bozfix-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bozfix-com/hosts/bozfix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bozfix-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://bozfix.com/blog
- group: auth
  href: https://artifacts.apis.io/bozfix-com/security/bozfix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bozfix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bozfix.com/
coverage:
  checked: '2026-11-03'
  detail: Developer API page provides only HTML documentation and requires an API key, no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://bozfix.com/api-dokuman.php
  reason: auth-required
  state: gated
created: '2026-11-02'
description: BOZFIX is a free service platform based in Antalya, Turkey, connecting customers with verified local craftsmen, service providers, and motorcycle couriers. The platform offers transparent pricing, 24/7 emergency assistance, and a 30‑day guarantee on work. It supports multiple languages and provides a searchable marketplace for services like electricians, plumbers, and more, without taking a commission from providers.
image: https://bozfix.com/img/icon-512.png
layout: provider
modified: '2026-11-02'
name: BOZFIX
nav: Providers
network: true
overview: 'BOZFIX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Marketplace, Turkey, and Free.


  BOZFIX''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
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
  previous_composite: 5.7
  provenance:
    mcp: unknown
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
  name: BOZFIX Domain Security
  slug: bozfix-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bozfix-com
tags:
- Company
- Services
- Marketplace
- Turkey
- Free
website: https://bozfix.com/
---
