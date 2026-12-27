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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/techstyle-fashion-group/security/techstyle-fashion-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techstyle-fashion-group-domain-security.yml
coverage:
  checked: '2026-08-29'
  detail: 'TechStyle Fashion Group has no corporate web presence left to profile: techstyle.com 301s to www.techstylefashiongroup.com, which refuses TLS on port 443 entirely and answers plain HTTP with a Gandi domain-parking page for every path — including /openapi.json, /llms.txt and every /.well-known/* probe — while techstyleos.com, the TechStyle OS platform domain, is parked the same way; api.techstyle.com, developer.techstyle.com, docs.techstyle.com and developer.techstylefashiongroup.com do not resolve at all, there is no GitHub organization, and the only first-party API hosts that exist belong to the operating brands (gateway.fabletics.com, gateway.savagex.com), which answer 403 to everything and are profiled as separate providers. The existing Website pointer to a Hiive secondary-market listing was removed — a trading-venue page is not the company''s own web presence.'
  evidence:
  - status: 301
    url: https://techstyle.com/
  - status: 200
    url: http://www.techstylefashiongroup.com/
  - status: 200
    url: http://www.techstylefashiongroup.com/openapi.json
  - status: 200
    url: http://www.techstylefashiongroup.com/llms.txt
  - status: 200
    url: http://www.techstylefashiongroup.com/.well-known/agent-card.json
  - status: 200
    url: http://www.techstylefashiongroup.com/.well-known/security.txt
  - status: 200
    url: http://www.techstyleos.com/
  - status: 403
    url: https://gateway.fabletics.com/openapi.json
  - status: 403
    url: https://gateway.savagex.com/openapi.json
  - status: 404
    url: https://api.github.com/orgs/techstyle
  - status: 404
    url: https://api.github.com/orgs/techstyleos
  - status: 404
    url: https://www.fabletics.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: 'TechStyle Fashion Group is the El Segundo, California holding company founded in March 2010 by Don Ressler and Adam Goldenberg as JustFab Inc. and renamed TechStyle Fashion Group in August 2016. It builds and operates direct-to-consumer membership fashion brands on a shared, proprietary commerce and personalization platform once marketed as TechStyle OS — Fabletics (with the Yitty shapewear line), Savage X Fenty, JustFab, ShoeDazzle and FabKids — selling apparel, footwear, activewear, intimates and accessories through a VIP membership subscription that gives members monthly credits, member pricing and a monthly skip window. The group reported more than five million paying VIP members and roughly $800 million in revenue as of 2019, and has since reorganized so that Fabletics, Savage X Fenty and the Global Fashion Brands unit (JustFab, ShoeDazzle, FabKids) run as standalone operating companies on the shared supply chain, fulfillment and technology stack. The TechStyle corporate
  identity itself has been retired: both techstyle.com and techstyleos.com now redirect to a Gandi domain-parking page at techstylefashiongroup.com that answers on plain HTTP only, so the group publishes no corporate site, no developer program, no API reference and no machine-readable contract of its own. The live API surface belongs to the operating brands, which are profiled separately in this network.'
layout: provider
modified: '2026-08-29'
name: Techstyle Fashion Group
nav: Providers
network: true
overview: Techstyle Fashion Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Retail, and E-Commerce.
random_paper: 12
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.41
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 2.4
  provenance: null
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
  name: Techstyle Fashion Group Domain Security
  slug: techstyle-fashion-group-domain-security
  summary_line: DMARC
slug: techstyle-fashion-group
tags:
- Company
- Fashion
- Apparel
- Retail
- E-Commerce
- Direct to Consumer
- Subscription
- Holding Company
---
