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
  href: https://artifacts.apis.io/kashet/hosts/kashet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kashet-hosts.yml
- group: other
  href: https://artifacts.apis.io/kashet/vendors/kashet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kashet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kashet.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kashet.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/kashet/security/kashet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kashet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kashet.com
coverage:
  checked: '2026-12-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered on the provider's hosts.
  evidence:
  - status: 200
    url: https://kashet.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Kashet Ltd. provides regulated digital finance solutions, offering multi‑currency accounts, foreign exchange, domestic and international payments, and Open Banking integration for private banks and direct customers. Based in London, Kashet combines traditional banking services with digital asset capabilities under FCA regulation, aiming to deliver secure, efficient, and user‑friendly financial services across Europe.
image: https://cdn.prod.website-files.com/6401cccd68e6690015b268aa/64240a2611cb03104253669c_Kashet-home-Seo-image.webp
layout: provider
modified: '2026-12-04'
name: Kashet
nav: Providers
network: true
overview: Kashet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Digital Banking, Payments, and Regulated.
random_paper: 0
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kashet/kashet-2026-12-08T222502.png
security:
- kind: domain-security
  name: Kashet Domain Security
  slug: kashet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kashet
tags:
- Company
- Finance
- Digital Banking
- Payments
- Regulated
website: https://kashet.com
---
