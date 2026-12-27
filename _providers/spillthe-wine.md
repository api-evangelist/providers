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
- description: 'Wine country guides: where to taste, by region'
  name: Spill API
  slug: spill-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spillthe-wine/llms/spillthe-wine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spillthe-wine-llms.txt
- group: other
  href: https://artifacts.apis.io/spillthe-wine/hosts/spillthe-wine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spillthe-wine-hosts.yml
- group: other
  href: https://artifacts.apis.io/spillthe-wine/vendors/spillthe-wine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spillthe-wine-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spillthe.wine/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spillthe.wine/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.spillthe.wine/press
- group: docs
  title: ''
  type: Documentation
  url: https://www.spillthe.wine/guides
- group: auth
  href: https://artifacts.apis.io/spillthe-wine/security/spillthe-wine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spillthe-wine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spillthe.wine/
created: '2026-11-25'
description: Spill is a winery‑finding platform that helps wine enthusiasts discover, plan, and share trips to wineries worldwide. Users can browse regional guides, filter by preferences such as dog‑friendliness, outdoor seating, price, and varietals, build personalized wish‑lists, create itineraries, and keep a wine journal. The service also offers event listings, community recommendations, and tools for wineries to claim and update their listings. Spill aims to simplify wine travel and foster a community of explorers.
image: https://www.spillthe.wine/og-image.png
layout: provider
modified: '2026-11-25'
name: Spill
nav: Providers
network: true
overview: 'Spill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wine, Travel, Community, Platform, and Discovery.


  Spill''s developer surface includes documentation and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spill Domain Security
  slug: spillthe-wine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spillthe-wine
tags:
- Wine
- Travel
- Community
- Platform
- Discovery
- Wine Enthusiasts
website: https://spillthe.wine/
---
