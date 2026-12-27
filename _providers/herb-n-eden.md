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
  href: https://artifacts.apis.io/herb-n-eden/llms/herb-n-eden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herb-n-eden-llms.txt
- group: agent
  href: https://artifacts.apis.io/herb-n-eden/well-known/herb-n-eden-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/herb-n-eden-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.herbneden.com/policies/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://www.herbneden.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.herbneden.com/account/login
- group: other
  href: https://artifacts.apis.io/herb-n-eden/hosts/herb-n-eden-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/herb-n-eden-hosts.yml
- group: other
  href: https://artifacts.apis.io/herb-n-eden/vendors/herb-n-eden-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/herb-n-eden-vendors.yml
- group: auth
  href: https://artifacts.apis.io/herb-n-eden/security/herb-n-eden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herb-n-eden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://herbneden.com
coverage:
  checked: '2026-12-03'
  detail: Herb'N Eden operates a Shopify storefront with no public API surface.
  evidence:
  - status: 200
    url: https://www.herbneden.com
  reason: tenant-only
  state: none
created: '2026-12-03'
description: Herb'N Eden is a private, for‑profit company in the agricultural technology sector that specializes in the cultivation, processing, and distribution of specialty herbs. It operates a modern, sustainable farming operation that leverages digital platforms to connect growers, retailers, and consumers worldwide. The business offers a curated selection of high‑quality herbs, provides detailed product information, and supports e‑commerce sales through its Shopify storefront. While the company does not expose a public API, it maintains an online presence that showcases its product catalog, sustainability practices, and contact information for wholesale inquiries. Public information is limited to secondary‑market listings and the company’s own website.
image: http://www.herbneden.com/cdn/shop/files/HNE_logo_landscape_green.png?v=1687464226
layout: provider
modified: '2026-12-03'
name: Herb'N Eden
nav: Providers
network: true
overview: Herb'N Eden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Herbs, and E-Commerce.
random_paper: 29
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 19.1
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
  previous_composite: 1.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herb-n-eden/herb-n-eden-2026-12-08T214431.png
security:
- kind: domain-security
  name: Herb'N Eden Domain Security
  slug: herb-n-eden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herb-n-eden
tags:
- Company
- Agriculture
- AgTech
- Herbs
- E-Commerce
website: https://herbneden.com
---
