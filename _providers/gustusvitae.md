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
  href: https://artifacts.apis.io/gustusvitae/llms/gustusvitae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gustusvitae-llms.txt
- group: agent
  href: https://artifacts.apis.io/gustusvitae/well-known/gustusvitae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gustusvitae-well-known.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gustusvitae.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.gustusvitae.com/account/login
- group: other
  href: https://artifacts.apis.io/gustusvitae/hosts/gustusvitae-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gustusvitae-hosts.yml
- group: other
  href: https://artifacts.apis.io/gustusvitae/vendors/gustusvitae-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gustusvitae-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gustusvitae/security/gustusvitae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gustusvitae-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gustusvitae.com
coverage:
  checked: '2026-12-23'
  detail: Gustusvitae runs on Shopify and only exposes Shopify‑hosted GraphQL, not a provider‑owned API
  evidence:
  - status: 200
    url: https://gustusvitae.com/api/graphql
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Gustus Vitae is a California‑based gourmet seasonings company offering small‑batch infused sea salts, flavored cane sugars, and spice blends. Their products are hand‑packed, featured on Oprah’s Favorite Things 2024, and ship free across the US. The brand focuses on high‑quality, natural ingredients and provides a range of culinary enhancements for home cooks and chefs alike.
image: https://cdn.shopify.com/s/files/1/0251/1224/8368/files/Final_No_Layers.jpg?height=628&pad_color=fff&v=1613732074&width=1200
layout: provider
modified: '2026-12-02'
name: Gustus Vitae
nav: Providers
network: true
overview: Gustus Vitae is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gourmet, Seasonings, E-Commerce, and Food.
random_paper: 20
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.2
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gustusvitae/gustusvitae-2026-12-08T213624.png
security:
- kind: domain-security
  name: Gustus Vitae Domain Security
  slug: gustusvitae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gustusvitae
tags:
- Company
- Gourmet
- Seasonings
- E-Commerce
- Food
website: https://www.gustusvitae.com
---
