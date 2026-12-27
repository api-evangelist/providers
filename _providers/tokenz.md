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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tokenz/llms/tokenz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenz-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokenz/well-known/tokenz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokenz-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokenz/hosts/tokenz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tokenz-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokenz/vendors/tokenz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tokenz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenz.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenz.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://tokenz.com/account/login
- group: auth
  href: https://artifacts.apis.io/tokenz/security/tokenz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenz.com/
coverage:
  checked: '2026-12-25'
  detail: Tokenz is a Shopify e‑commerce storefront with no public developer API.
  evidence:
  - status: 200
    url: https://tokenz.com/
  reason: not-a-software-company
  state: none
created: '2026-12-25'
description: Tokenz is an Indian e‑commerce Shopify store offering organic and handmade handicraft products. The public website tokenz.com presents a catalog of artisanal items, with typical Shopify storefront features such as product listings, shopping cart, and checkout flow. The site identifies itself as "Indian Handicrafts Store - Organic & Handmade Products Shopping – TOKENZ" and includes standard Shopify metadata and assets.
image: https://cdn.shopify.com/s/files/1/0276/5317/7405/files/Tokenz_Final_Logo-01.png?height=628&pad_color=fff&v=1614295438&width=1200
layout: provider
modified: '2026-12-25'
name: Tokenz
nav: Providers
network: true
overview: Tokenz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Handicrafts, Shopify, and Organic.
random_paper: 27
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tokenz Domain Security
  slug: tokenz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tokenz
tags:
- Company
- E-Commerce
- Handicrafts
- Shopify
- Organic
website: https://tokenz.com/
---
