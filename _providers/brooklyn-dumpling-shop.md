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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/brooklyn-dumpling-shop/llms/brooklyn-dumpling-shop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brooklyn-dumpling-shop-llms.txt
- group: other
  href: https://artifacts.apis.io/brooklyn-dumpling-shop/hosts/brooklyn-dumpling-shop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brooklyn-dumpling-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/brooklyn-dumpling-shop/vendors/brooklyn-dumpling-shop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brooklyn-dumpling-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brooklyn-dumpling-shop/security/brooklyn-dumpling-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brooklyn-dumpling-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brooklyndumplingshop.com
coverage:
  checked: '2026-10-06'
  detail: The Brooklyn Dumpling Shop website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.brooklyndumplingshop.com
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Brooklyn Dumpling Shop is a modern Asian‑inspired fast‑casual restaurant brand that serves dumplings, bowls, and other Asian‑fusion dishes across the United States and Canada. Founded in 2021 in New York City, it has grown to multiple locations, retail partners, sports venues, and entertainment sites. The company offers online ordering, catering, a loyalty program, and franchise opportunities, aiming to make bite‑size foods a staple for a broad audience.
layout: provider
modified: '2026-10-06'
name: Brooklyn Dumpling Shop
nav: Providers
network: true
overview: Brooklyn Dumpling Shop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Fast Casual, Asian Fusion, and Dumplings.
random_paper: 36
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 6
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
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: derived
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
  name: Brooklyn Dumpling Shop Domain Security
  slug: brooklyn-dumpling-shop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brooklyn-dumpling-shop
tags:
- Company
- Restaurant
- Fast Casual
- Asian Fusion
- Dumplings
website: https://www.brooklyndumplingshop.com
---
