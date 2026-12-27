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
- description: GrowSari provides a mobile-first super-app platform for small retail stores in the Philippines, enabling inventory ordering, sales management, digital payments, and Growcoins.
  name: GrowSari API
  slug: growsari-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/growsari/hosts/growsari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growsari-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growsari.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growsari.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://supertindera.growsari.com/blog/
- group: auth
  href: https://artifacts.apis.io/growsari/security/growsari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growsari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growsari.com/
coverage:
  checked: '2026-12-03'
  detail: GraphQL endpoint https://growsari.com/graphql returns 403, indicating API access requires authentication.
  evidence:
  - status: 403
    url: https://growsari.com/graphql
  reason: auth-required
  state: gated
created: '2026-12-02'
description: GrowSari is a technology platform that empowers small retail stores (sari‑sari stores) and vendors in the Philippines with a mobile‑first super‑app. The app enables store owners to order inventory, manage sales, accept digital payments, and access services such as load, bill payments, and a proprietary digital currency called Growcoins. It connects over 50,000 stores to suppliers, offering affordable, convenient, and reliable solutions to help micro‑entrepreneurs grow their businesses.
image: https://growsari.com/wp-content/uploads/2021/06/Logo_W.png
layout: provider
modified: '2026-12-02'
name: GrowSari
nav: Providers
network: true
overview: 'GrowSari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Philippines, Mobile App, and Super App.


  GrowSari''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growsari/growsari-2026-12-08T213441.png
security:
- kind: domain-security
  name: GrowSari Domain Security
  slug: growsari-domain-security
  summary_line: TLSv1.3 · DMARC
slug: growsari
tags:
- Company
- Retail
- Philippines
- Mobile App
- Super App
website: https://growsari.com/
---
