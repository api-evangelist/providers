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
- group: company
  title: ''
  type: Website
  url: https://www.gireve.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gireve.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gireve.com/blog/feed/
- group: start
  title: ''
  type: Login
  url: https://connect-place.gireve.com/login/
- group: operate
  title: ''
  type: Support
  url: https://www.gireve.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gireve.com/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gireve.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/gireve/llms/gireve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gireve-llms.txt
- group: auth
  href: https://artifacts.apis.io/gireve/security/gireve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gireve-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gireve/terms/gireve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gireve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gireve/privacy/gireve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gireve-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gireve/data-license/gireve-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gireve-data-license.yml
created: '2026-07-17'
description: Gireve is a B2B digital platform for electric-vehicle charging and new-mobility services, connecting charge point operators (CPOs), e-mobility service providers (eMSPs), and EV drivers across Europe. Its interoperability hub powers EV charging roaming, clearing and transaction settlement, Plug & Charge, smart charging, and mobility data services, spanning 680,000+ connected charging points and roughly one million monthly roaming transactions across 13,000+ signed agreements. Technical integration is delivered to connected operators over an OCPI-based hub through the Connect Place B2B platform; Gireve does not publish a public self-serve developer portal or OpenAPI specification.
image: https://www.gireve.com/wp-content/uploads/2022/06/Gireve_Logos_RVB_Master_Icon_RVB.svg
layout: provider
modified: '2026-07-19'
name: Gireve
nav: Providers
network: true
overview: 'Gireve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Electric Vehicles, EV Charging, and Roaming.


  Gireve''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gireve/gireve-2026-07-25T215830.png
security:
- kind: domain-security
  name: Gireve Domain Security
  slug: gireve-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gireve
tags:
- Company
- Climate
- Electric Vehicles
- EV Charging
- Roaming
- Interoperability
- Mobility
- OCPI
- Energy
website: https://www.gireve.com/
---
