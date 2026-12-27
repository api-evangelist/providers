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
  href: https://artifacts.apis.io/parlevel/security/parlevel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parlevel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parlevelsystems.com/
- group: operate
  title: ''
  type: Support
  url: https://www.parlevelsystems.com/customer-support/
- group: start
  title: ''
  type: SignUp
  url: https://www.parlevelsystems.com/demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://365retailmarkets.com/consumer-policy/
created: '2026-07-17'
description: Parlevel Systems is a San Antonio-based vending technology company (founded 2012, now part of 365 Retail Markets) providing a Vending Management System (VMS) and related tools for unattended retail operators across vending, micro markets, and office coffee service. The platform covers real-time machine telemetry, dynamic route optimization, cashless payments (PayPlus), inventory and warehouse management, and cash accountability. No public developer API, developer portal, OpenAPI/AsyncAPI specification, SDK, or documented webhook surface was found during enrichment; this profile captures the company's public identity and probed domain security only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parlevel.png
layout: provider
modified: '2026-07-20'
name: Parlevel
nav: Providers
network: true
overview: 'Parlevel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vending, Unattended Retail, Micro Markets, and Payments.


  Parlevel''s developer surface includes support, signup flow, and 3 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parlevel/parlevel-2026-08-07T191446.png
security:
- kind: domain-security
  name: Parlevel Domain Security
  slug: parlevel-domain-security
  summary_line: TLSv1.2 · DMARC
slug: parlevel
tags:
- Company
- Vending
- Unattended Retail
- Micro Markets
- Payments
- Inventory
- Software-as-a-Service
website: https://parlevelsystems.com/
---
