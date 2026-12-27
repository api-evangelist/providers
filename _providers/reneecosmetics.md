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
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for e‑commerce data.
  name: Reneecosmetics GraphQL API
  slug: reneecosmetics-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reneecosmetics/llms/reneecosmetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reneecosmetics-llms.txt
- group: agent
  href: https://artifacts.apis.io/reneecosmetics/well-known/reneecosmetics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reneecosmetics-well-known.yml
- group: other
  href: https://artifacts.apis.io/reneecosmetics/hosts/reneecosmetics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reneecosmetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/reneecosmetics/vendors/reneecosmetics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reneecosmetics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reneecosmetics.in/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reneecosmetics.in/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/reneecosmetics/security/reneecosmetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reneecosmetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reneecosmetics.in
created: '2026-12-20'
description: Reneecosmetics is an Indian makeup brand redefining beauty with a high‑quality, cruelty‑free, FDA‑approved range of cosmetics. The company offers lipsticks, foundations, skincare, fragrances and accessories, emphasizing empowerment of women and innovative product development. It operates an online store at reneecosmetics.in and provides APIs for e‑commerce integration.
image: http://www.reneecosmetics.in/cdn/shop/files/Renee-White-Black_1.jpg?v=1743683476
layout: provider
modified: '2026-12-20'
name: Reneecosmetics
nav: Providers
network: true
overview: Reneecosmetics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cosmetics, Makeup, Skincare, Hair Care, and Fragrance.
random_paper: 17
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reneecosmetics Domain Security
  slug: reneecosmetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reneecosmetics
tags:
- Cosmetics
- Makeup
- Skincare
- Hair Care
- Fragrance
- Beauty Accessories
website: https://www.reneecosmetics.in
---
