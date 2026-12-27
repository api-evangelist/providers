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
- group: auth
  href: https://artifacts.apis.io/dgit/security/dgit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dgit-domain-security.yml
- group: company
  title: CSG Systems International (successor to DGIT Systems)
  type: Website
  url: https://www.csgi.com/
- group: build
  title: DGIT Systems on GitHub
  type: GitHubOrganization
  url: https://github.com/dgitsystems
created: '2026-07-17'
description: 'DGIT Systems is a Melbourne, Australia telecommunications software vendor best known for Telflow, an order-management and service-orchestration (BSS/OSS) platform used by communications service providers to design, quote, order and fulfil connectivity products. DGIT was surfaced as a portfolio company of Sierra Ventures. As of this enrichment pass the company has no independent public web presence: its product domains dgitsystems.com and telflow.com both 308-redirect to csgi.com, indicating DGIT has been absorbed into CSG Systems International, and the domain listed by the Sierra Ventures portfolio page (dgit.us) is an Afternic/GoDaddy for-sale parking page rather than a company site. No developer portal, API documentation, OpenAPI specification, SDK or package surface could be located.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dgit.png
layout: provider
modified: '2026-07-20'
name: DGIT
nav: Providers
network: true
overview: DGIT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Telecommunications, BSS, and OSS.
random_paper: 24
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.82
      facet: regulatory
      mean: 20.4
      score: 1.6
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dgit/dgit-2026-07-25T211855.png
security:
- kind: domain-security
  name: DGIT Domain Security
  slug: dgit-domain-security
  summary_line: DNSSEC
slug: dgit
tags:
- Company
- Software-as-a-Service
- Telecommunications
- BSS
- OSS
- Order Management
- Service Orchestration
- Australia
- Acquired
website: https://www.csgi.com/
---
