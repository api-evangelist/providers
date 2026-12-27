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
- group: other
  href: https://artifacts.apis.io/simply-better-brands/hosts/simply-better-brands-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simply-better-brands-hosts.yml
- group: other
  href: https://artifacts.apis.io/simply-better-brands/vendors/simply-better-brands-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/simply-better-brands-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simplybetterbrands.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simplybetterbrands.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/simply-better-brands/security/simply-better-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simply-better-brands-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simplybetterbrands.com/
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the API host despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.simplybetterbrands.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Simply Better Brands is a consumer‑focused brand that creates and markets a range of lifestyle products designed to improve everyday experiences. The company emphasizes quality, sustainability, and innovative design across its offerings, which include home goods, personal care items, and wellness accessories. By leveraging direct‑to‑consumer channels and strategic partnerships, Simply Better Brands aims to deliver value and convenience to its customers while maintaining a strong commitment to ethical sourcing and environmental responsibility.
image: http://static1.squarespace.com/static/6088478ba0be2d451473a8d9/t/60b468c731a2b10519b5635f/1622436039618/Simply+Better+Brands+Logo.png?format=1500w
layout: provider
modified: '2026-12-21'
name: Simply Better Brands
nav: Providers
network: true
overview: Simply Better Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Goods, Lifestyle, Sustainability, and Direct to Consumer.
random_paper: 0
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
  name: Simply Better Brands Domain Security
  slug: simply-better-brands-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simply-better-brands
tags:
- Company
- Consumer Goods
- Lifestyle
- Sustainability
- Direct to Consumer
website: https://www.simplybetterbrands.com/
---
