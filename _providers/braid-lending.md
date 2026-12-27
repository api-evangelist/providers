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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.pylonlending.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pylonlending.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.pylonlending.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.pylonlending.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pylonlending.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pylonlending.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pylon-lending
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/pylonlending
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/braid-75b6
- group: auth
  href: https://artifacts.apis.io/braid-lending/security/braid-lending-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braid-lending-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/braid-lending/well-known/braid-lending-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braid-lending-well-known.yml
created: '2026-07-17'
description: Pylon (formerly Braid Lending) is an AI-native mortgage infrastructure company founded in 2022 and headquartered in New York, New York, backed by investors including 500 Global and Citi. Pylon operates as "America's mortgage rails," an API-first, MCP-native platform that lets brokers, fintechs, lenders, and banks build and automate mortgage origination end to end — from application through underwriting, decisioning, compliance, and capital markets settlement. Every aspect of mortgage fulfillment is powered by APIs, complemented by a white-label "Elements" UI component library for embedding fully digital, autonomous mortgage experiences. The public developer surface (API reference, integration guides, and a live playground) is gated behind a developer-access request form, so no public OpenAPI, SDKs, or hosted docs were discoverable during enrichment.
image: https://pylonwp.wpenginepowered.com/wp-content/uploads/2026/03/Pylon-featured-image.png
layout: provider
modified: '2026-07-18'
name: Pylon (formerly Braid Lending)
nav: Providers
network: true
overview: 'Pylon (formerly Braid Lending) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Fintech, and Mortgage Origination.


  Pylon (formerly Braid Lending)''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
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
screenshot: https://apis.io/screenshots/braid-lending/braid-lending-2026-07-25T203658.png
security:
- kind: domain-security
  name: Pylon (formerly Braid Lending) Domain Security
  slug: braid-lending-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: braid-lending
tags:
- Company
- Mortgage
- Lending
- Fintech
- Mortgage Origination
- Capital Markets
- Compliance
- API-First
- MCP-Native
website: https://www.pylonlending.com
---
