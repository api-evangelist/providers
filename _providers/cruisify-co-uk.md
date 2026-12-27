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
- group: agent
  href: https://artifacts.apis.io/cruisify-co-uk/llms/cruisify-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cruisify-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/cruisify-co-uk/hosts/cruisify-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cruisify-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/cruisify-co-uk/vendors/cruisify-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cruisify-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cruisify.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cruisify.co.uk/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.cruisify.co.uk/guides
- group: auth
  href: https://artifacts.apis.io/cruisify-co-uk/security/cruisify-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cruisify-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cruisify.co.uk/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.cruisify.co.uk/mcp
  - status: 200
    url: https://cruisify.co.uk/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: Cruisify is a UK‑based cruise comparison platform that aggregates cruises from major cruise lines, both ocean and river, into a single searchable interface. Users can filter by destination, departure port, month, cruise line, ship, or even describe their ideal cruise in free text. The service displays prices in pounds, indicates what each price includes, and notes the last verification date. When a user selects a cruise, they are redirected to the cruise line or travel agent to complete the booking; Cruisify does not sell cruises, handle bookings, or process payments. The platform operates independently, without endorsement or sponsorship from any cruise line, and uses affiliate links that may generate commissions without influencing result ordering.
image: https://www.cruisify.co.uk/opengraph-image?c00dca9c9d96972c
layout: provider
modified: '2026-11-04'
name: Cruisify
nav: Providers
network: true
overview: 'Cruisify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Cruise, Comparison, United Kingdom, and Platform.


  Cruisify''s developer surface includes documentation and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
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
  previous_composite: 10.0
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Cruisify Domain Security
  slug: cruisify-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cruisify-co-uk
tags:
- Travel
- Cruise
- Comparison
- United Kingdom
- Platform
website: https://www.cruisify.co.uk/
---
