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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://nikahsatu.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nikahsatu.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nikahsatu.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://nikahsatu.com/blog/
- group: auth
  href: https://artifacts.apis.io/nikahsatu/security/nikahsatu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nikahsatu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nikahsatu/terms/nikahsatu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nikahsatu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nikahsatu/privacy/nikahsatu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nikahsatu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nikahsatu/eligibility/nikahsatu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nikahsatu-eligibility.yml
created: '2026-07-17'
description: Nikahsatu is a Malaysian wedding-planning marketplace that helps couples plan and budget their weddings more easily and affordably. The consumer-facing platform curates venue packages across Kuala Lumpur, Selangor, Johor, Melaka, Penang and other Malaysian states, along with wedding vendor services such as digital and printed invitations, photography and videography, traditional songket attire, and custom gift boxes, bundled into coordinated all-in-one wedding packages with promotional rebates. It is built on WordPress/WooCommerce and surfaced in the API Evangelist network as a portfolio company of 500 Global. As of this enrichment pass Nikahsatu publishes no public API, developer portal, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nikahsatu.png
layout: provider
modified: '2026-07-20'
name: Nikahsatu
nav: Providers
network: true
overview: 'Nikahsatu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weddings, Marketplace, Event, and E-Commerce.


  Nikahsatu''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nikahsatu/nikahsatu-2026-08-07T185300.png
security:
- kind: domain-security
  name: Nikahsatu Domain Security
  slug: nikahsatu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nikahsatu
tags:
- Company
- Weddings
- Marketplace
- Event
- E-Commerce
- Malaysia
- Consumer
website: https://nikahsatu.com
---
