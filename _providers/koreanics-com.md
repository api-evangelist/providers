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
- description: Provides access to Korean legislative and regulatory data, including bills, laws, and policy analyses.
  name: Koreanics API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/koreanics-com/hosts/koreanics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koreanics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koreanics-com/vendors/koreanics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koreanics-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/koreanics-com/security/koreanics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koreanics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koreanics.com/
- group: company
  title: ''
  type: About
  url: https://koreanics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koreanics.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://koreanics.com/contact
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.koreanics.com/openapi.json
  - status: 0
    url: https://api.koreanics.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Koreanics provides Korea’s legislative and regulatory intelligence, offering weekly briefs, detailed bill analyses, and comprehensive guides across sectors such as technology policy, trade, energy, finance, labor, health, competition, real estate, education, and industrial policy. The platform aggregates and translates Korean laws and decrees, delivering insights to help stakeholders stay informed about legal developments and policy changes in South Korea.
image: https://koreanics.com/wp-content/uploads/2026/09/share-default.png
layout: provider
modified: '2026-11-14'
name: Koreanics
nav: Providers
network: true
overview: Koreanics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legislative, Regulatory, Intelligence, and South Korea.
random_paper: 3
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 6.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koreanics-com/koreanics-com-2026-12-08T223346.png
security:
- kind: domain-security
  name: Koreanics Domain Security
  slug: koreanics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koreanics-com
tags:
- Company
- Legislative
- Regulatory
- Intelligence
- South Korea
- Policy
website: https://koreanics.com/
---
