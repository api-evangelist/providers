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
- description: API for digital cleaning services and hotel room management provided by Edeyans.
  name: Digital Cleaning Service API
  slug: digital-cleaning-service-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/edeyans/hosts/edeyans-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edeyans-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://corporate.edeyans.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.edeyans.com/news/
- group: auth
  href: https://artifacts.apis.io/edeyans/security/edeyans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edeyans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.edeyans.com
- group: docs
  title: ''
  type: Documentation
  url: https://corporate.edeyans.com/service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.edeyans.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.edeyans.com/terms-of-service/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://corporate.edeyans.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: 株式会社イーデヤンス (EDEYANS) provides digital cleaning services for hotel rooms, leveraging AI and real‑time data integration to streamline housekeeping operations. The company offers platforms such as Jtas for lost‑item management and NEHOPS for enhanced connectivity, serving hotels worldwide with tools that automate room‑card tracking, AI‑driven analytics, and integration with partners like tap and NEHOPS. Their mission is to support global hospitality and create memorable guest experiences through innovative technology.
image: https://corporate.edeyans.com/esys/wp-content/uploads/2024/05/edeyans20245.jpg
layout: provider
modified: '2026-11-30'
name: 株式会社イーデヤンス
nav: Providers
network: true
overview: '株式会社イーデヤンス is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Artificial Intelligence, Digital Cleaning, and Japan.


  株式会社イーデヤンス''s developer surface includes documentation and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 9.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edeyans/edeyans-2026-12-08T203235.png
security:
- kind: domain-security
  name: 株式会社イーデヤンス Domain Security
  slug: edeyans-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edeyans
tags:
- Company
- Hospitality
- Artificial Intelligence
- Digital Cleaning
- Japan
website: https://corporate.edeyans.com
---
