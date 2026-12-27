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
  href: https://artifacts.apis.io/zentiva/hosts/zentiva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zentiva-hosts.yml
- group: other
  href: https://artifacts.apis.io/zentiva/vendors/zentiva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zentiva-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zentiva.com/legal-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.zentiva.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.zentiva.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/zentiva/security/zentiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zentiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zentiva.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zentiva.com/gdpr
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 0
    url: https://api.zentiva.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Zentiva is a European generic medicines manufacturer focused on providing high-quality, affordable pharmaceuticals to over 100 million people across Europe. The company operates multiple manufacturing sites, partners with external producers, and offers a broad portfolio of generic products, emphasizing sustainability, transparency, and innovation in drug development and distribution.
image: https://edge.sitecorecloud.io/zentivagrou6390-zentivac065-prod462e-bb7d/media/Project/zentiva/zentiva/headline/Photo.png?h=600&iar=0&w=1055
layout: provider
modified: '2026-12-14'
name: Zentiva
nav: Providers
network: true
overview: Zentiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Generic Medicines, Europe, and Healthcare.
random_paper: 9
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 5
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
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zentiva Domain Security
  slug: zentiva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zentiva
tags:
- Company
- Pharmaceuticals
- Generic Medicines
- Europe
- Healthcare
website: https://www.zentiva.com
---
