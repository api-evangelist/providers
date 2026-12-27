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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: On-device RESTful management API served by each CENTAURI wireless laser device over HTTPS with token-based authentication. Used to view and modify device configuration, alignment, and monitoring setti
  name: CENTAURI Management API
  slug: centauri-management-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://transcelestial.com/feed/
- group: company
  title: ''
  type: Website
  url: https://transcelestial.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.transcelestial.com/support/solutions/articles/51000235505-centauri-product-manual
- group: operate
  title: ''
  type: Support
  url: https://support.transcelestial.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.transcelestial.com
- group: company
  title: ''
  type: Blog
  url: https://transcelestial.com/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.transcelestial.com/support/solutions/articles/51000287514-centauri-software-release-notes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcelestial.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcelestial.com/terms
- group: auth
  href: https://artifacts.apis.io/transcelestial/authentication/transcelestial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcelestial-authentication.yml
- group: build
  href: https://artifacts.apis.io/transcelestial/cli/transcelestial-cli.yml
  title: ''
  type: CLI
  url: cli/transcelestial-cli.yml
- group: auth
  href: https://artifacts.apis.io/transcelestial/security/transcelestial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcelestial-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/transcelestial/terms/transcelestial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcelestial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcelestial/privacy/transcelestial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcelestial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcelestial/eligibility/transcelestial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcelestial-eligibility.yml
created: '2026-07-17'
description: Transcelestial is a Singapore-based wireless laser communications company building CENTAURI, a line of compact free-space optical (laser) devices that deliver high-speed, low-latency connectivity of up to 25 Gbps as a rapid-to-deploy alternative to fiber and RF backhaul. CENTAURI links buildings, cell towers, and street-level infrastructure, and the company is extending its optical network toward LEO satellites for global inter-continental connectivity. Each CENTAURI device exposes an on-device RESTful management API (over HTTPS with token-based authentication) alongside SNMP monitoring and a device CLI for configuration and deployment.
image: https://transcelestial.com/wp-content/uploads/2022/08/logo_white.svg
layout: provider
modified: '2026-10-06'
name: Transcelestial
nav: Providers
network: true
overview: 'Transcelestial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laser Communications, Free-Space Optics, Wireless, and Connectivity.


  Transcelestial''s developer surface includes documentation, support, engineering blog, changelog, authentication, CLI, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 20.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transcelestial/transcelestial-2026-09-02T164118.png
security:
- kind: authentication
  name: Transcelestial Authentication
  slug: transcelestial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Transcelestial Domain Security
  slug: transcelestial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcelestial
tags:
- Company
- Laser Communications
- Free-Space Optics
- Wireless
- Connectivity
- Backhaul
- Telecommunications
- Networking
- Satellite
- Device Management
website: https://transcelestial.com
---
