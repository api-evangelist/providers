---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: HotelVALORA provides a digital platform for hotel owners and investors to analyze institutional scenarios and investment opportunities in hotel assets.
  name: HotelVALORA API
  slug: hotelvalora-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hotelvalora-com/authentication/hotelvalora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hotelvalora-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hotelvalora-com/llms/hotelvalora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotelvalora-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hotelvalora-com/well-known/hotelvalora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotelvalora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotelvalora-com/hosts/hotelvalora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotelvalora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotelvalora-com/vendors/hotelvalora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotelvalora-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hotelvalora.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hotelvalora.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.hotelvalora.com/guides
- group: auth
  href: https://artifacts.apis.io/hotelvalora-com/security/hotelvalora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelvalora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotelvalora.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.hotelvalora.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HotelVALORA provides a digital platform for hotel owners and investors to analyze institutional scenarios and investment opportunities in hotel assets. The service offers data-driven insights, market trends, and valuation tools to support strategic decision-making in the hospitality sector across Spanish and English markets.
layout: provider
modified: '2026-11-11'
name: HotelVALORA
nav: Providers
network: true
overview: 'HotelVALORA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Real Estate, Investment, Data Analytics, and Hotel Industry.


  HotelVALORA''s developer surface includes authentication, documentation, and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotelvalora-com/hotelvalora-com-2026-12-08T215121.png
security:
- kind: authentication
  name: HotelVALORA Authentication
  slug: hotelvalora-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HotelVALORA Domain Security
  slug: hotelvalora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hotelvalora-com
tags:
- Hospitality
- Real Estate
- Investment
- Data Analytics
- Hotel Industry
website: https://hotelvalora.com/
---
