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
    consent_identity: signal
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bestcarfinder-com/well-known/bestcarfinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bestcarfinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bestcarfinder-com/hosts/bestcarfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestcarfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bestcarfinder-com/vendors/bestcarfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bestcarfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bestcarfinder.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bestcarfinder.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.bestcarfinder.com/blog
- group: auth
  href: https://artifacts.apis.io/bestcarfinder-com/security/bestcarfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestcarfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestcarfinder.com/
- group: commercial
  href: https://artifacts.apis.io/bestcarfinder-com/terms/bestcarfinder-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestcarfinder-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestcarfinder-com/privacy/bestcarfinder-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestcarfinder-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestcarfinder-com/eligibility/bestcarfinder-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bestcarfinder-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bestcarfinder-com/ai-preferences/bestcarfinder-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bestcarfinder-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bestcarfinder-com/data-license/bestcarfinder-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bestcarfinder-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at https://api.bestcarfinder.com/openapi.json (no response).
  evidence:
  - status: 0
    url: https://api.bestcarfinder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Best Car Finder is an online marketplace that connects private car sellers and dealers with buyers across the United States. The platform offers listings for used cars, trucks, new cars, and specialty vehicles, providing detailed search filters, price comparisons, and a free listing service for sellers. It also includes tools like car valuation, dealer contact, and a “Best Deal” scoring system to help users find the best value. The site emphasizes privacy, allowing sellers to keep contact information hidden until they choose to share it.
image: https://www.bestcarfinder.com/images/logo_1200.png
layout: provider
modified: '2026-11-02'
name: Best Car Finder
nav: Providers
network: true
overview: 'Best Car Finder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Cars, Used Vehicles, and Automotive.


  Best Car Finder''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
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
  name: Best Car Finder Domain Security
  slug: bestcarfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bestcarfinder-com
tags:
- Company
- Marketplace
- Cars
- Used Vehicles
- Automotive
website: https://bestcarfinder.com/
---
