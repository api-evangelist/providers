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
  href: https://artifacts.apis.io/kaeva-app/llms/kaeva-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaeva-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/kaeva-app/well-known/kaeva-app-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaeva-app-app-security.txt
- group: agent
  href: https://artifacts.apis.io/kaeva-app/well-known/kaeva-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaeva-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaeva-app/hosts/kaeva-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaeva-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaeva-app/vendors/kaeva-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaeva-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.kaeva.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaeva.app/
- group: auth
  href: https://artifacts.apis.io/kaeva-app/security/kaeva-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaeva-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kaeva.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaeva.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaeva.app/terms/
coverage:
  checked: '2026-11-13'
  detail: No public API specifications or documentation were found for kaeva.app.
  evidence:
  - status: 404
    url: https://kaeva.app/openapi.json
  - status: 530
    url: https://api.kaeva.app/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-13'
description: Keroro operates a destination wedding and travel package marketplace, offering curated wedding, honeymoon, and travel experiences worldwide. The platform connects couples and travelers with vetted vendors, providing detailed itineraries, pricing hints, and the ability to request quotes. It features extensive destination listings, payment planning tools, and vendor management, aiming to simplify planning for global celebrations and trips.
image: https://kaeva.app/assets/kaeva-hero-poster.webp
layout: provider
modified: '2026-11-13'
name: Keroro
nav: Providers
network: true
overview: 'Keroro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wedding, Travel, Marketplace, Vendor, and Planning.


  Keroro''s developer surface includes documentation and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaeva-app/kaeva-app-2026-12-08T222313.png
security:
- kind: domain-security
  name: Keroro Domain Security
  slug: kaeva-app-domain-security
  summary_line: TLSv1.3
slug: kaeva-app
tags:
- Wedding
- Travel
- Marketplace
- Vendor
- Planning
website: https://kaeva.app/
---
