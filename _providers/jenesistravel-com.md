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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Travel planning API documented at the guides page.
  name: Jenesis Travel API
  slug: jenesis-travel
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jenesistravel-com/llms/jenesistravel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jenesistravel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jenesistravel-com/well-known/jenesistravel-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jenesistravel-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jenesistravel-com/hosts/jenesistravel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jenesistravel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jenesistravel-com/vendors/jenesistravel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jenesistravel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jenesistravel.com/help/terms
- group: operate
  title: ''
  type: Support
  url: https://jenesistravel.com/help/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jenesistravel.com/help/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://jenesistravel.com/journal/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JenesisTravel
- group: auth
  href: https://artifacts.apis.io/jenesistravel-com/security/jenesistravel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenesistravel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jenesistravel.com/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.jenesistravel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jenesis Travel is a boutique travel planning service specializing in bespoke journeys throughout Thailand. They offer personalized itineraries, group travel options, and curated experiences such as wellness retreats, honeymoons, family trips, weddings, and cultural tours. The company emphasizes expert human designers over algorithms, providing handpicked hotels, unique activities, and multilingual support to craft memorable travel experiences for discerning travelers.
image: https://jenesistravel.com/images/og/thailand-limestone-beach-viewpoint.jpg
layout: provider
modified: '2026-11-12'
name: Jenesis Travel
nav: Providers
network: true
overview: 'Jenesis Travel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Thailand, Boutique, Bespoke, and Group Travel.


  Jenesis Travel''s developer surface includes support, documentation, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.59
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/jenesistravel-com/jenesistravel-com-2026-12-08T221706.png
security:
- kind: domain-security
  name: Jenesis Travel Domain Security
  slug: jenesistravel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jenesistravel-com
tags:
- Travel
- Thailand
- Boutique
- Bespoke
- Group Travel
website: https://jenesistravel.com/
---
