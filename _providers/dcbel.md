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
- group: other
  href: https://artifacts.apis.io/dcbel/hosts/dcbel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dcbel-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.dcbel.energy/press
- group: auth
  href: https://artifacts.apis.io/dcbel/security/dcbel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dcbel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dcbel.energy
- group: company
  title: ''
  type: Blog
  url: https://www.dcbel.energy/blog
- group: operate
  title: ''
  type: Support
  url: https://www.dcbel.energy/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dcbel.energy/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dcbel.energy/privacy-policy
- group: company
  title: ''
  type: AboutUs
  url: https://www.dcbel.energy/about-us
- group: commercial
  href: https://artifacts.apis.io/dcbel/terms/dcbel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dcbel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dcbel/privacy/dcbel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dcbel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dcbel/eligibility/dcbel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dcbel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dcbel/ai-preferences/dcbel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dcbel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dcbel/data-license/dcbel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dcbel-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.dcbel.energy/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: Dcbel builds private energy grids for homes, offering the Ara system that integrates solar, battery storage, and vehicle-to-home charging. The company aims to provide reliable, flexible, and clean energy solutions, reducing dependence on traditional grids and enabling homeowners to generate, store, and use power independently. Their platform includes hardware, software, and services to manage energy flow, supporting sustainability and resilience.
image: https://cms-portal-c7ffe5bqbnatcfc0.a01.azurefd.net/api/media/file/ara-front-image.png
layout: provider
modified: '2026-10-22'
name: Dcbel
nav: Providers
network: true
overview: 'Dcbel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Cleantech, Home Energy, Solar, and Battery.


  Dcbel''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/dcbel/dcbel-2026-11-03T130343.png
security:
- kind: domain-security
  name: Dcbel Domain Security
  slug: dcbel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dcbel
tags:
- Energy
- Cleantech
- Home Energy
- Solar
- Battery
website: https://www.dcbel.energy
---
