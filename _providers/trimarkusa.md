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
- description: Developer portal for Trimark USA offering product information and integration details.
  name: Trimark USA API
  slug: trimark-usa-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/trimarkusa/hosts/trimarkusa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trimarkusa-hosts.yml
- group: other
  href: https://artifacts.apis.io/trimarkusa/vendors/trimarkusa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trimarkusa-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trimarkusa.com/sitemedia/siteresources/terms/privacy-notice.pdf
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trimarkusa.com/
- group: auth
  href: https://artifacts.apis.io/trimarkusa/security/trimarkusa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trimarkusa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trimarkusa.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trimarkusa.com/legal-terms?hsLang=en
coverage:
  checked: '2026-12-14'
  detail: Developer portal pages load via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.trimarkusa.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: TriMark USA, LLC provides foodservice equipment, design, and supply solutions across the United States. Their services include equipment rentals, chemical programs, exceptional design, white‑glove service, and curated collections for culinary professionals. With a focus on one‑stop resource delivery, TriMark USA supports distributors, restaurants, and institutions through a network of locations and a comprehensive catalog of products and services, emphasizing quality, reliability, and customer support.
layout: provider
modified: '2026-12-14'
name: TriMark USA
nav: Providers
network: true
overview: 'TriMark USA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Service, Equipment, Design, and Supplies.


  TriMark USA''s developer surface includes documentation and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TriMark USA Domain Security
  slug: trimarkusa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trimarkusa
tags:
- Company
- Food Service
- Equipment
- Design
- Supplies
- Distribution
website: https://trimarkusa.com
---
