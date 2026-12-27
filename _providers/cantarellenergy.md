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
- description: API documentation not publicly available; attempts to locate OpenAPI or other contracts returned none.
  name: Cantarell Energy API
  slug: cantarell-energy-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cantarellenergy/well-known/cantarellenergy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cantarellenergy-security.txt
- group: agent
  href: https://artifacts.apis.io/cantarellenergy/well-known/cantarellenergy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cantarellenergy-well-known.yml
- group: other
  href: https://artifacts.apis.io/cantarellenergy/hosts/cantarellenergy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cantarellenergy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cantarell.energy/en/terms
- group: auth
  title: ''
  type: Security
  url: https://cantarell.energy/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cantarell.energy/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://cantarell.energy/en/news
- group: other
  title: ''
  type: Leadership
  url: https://cantarell.energy/en/leadership
- group: auth
  href: https://artifacts.apis.io/cantarellenergy/security/cantarellenergy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cantarellenergy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cantarellenergy/security/cantarellenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cantarellenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cantarell.energy
- group: commercial
  href: https://artifacts.apis.io/cantarellenergy/terms/cantarellenergy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cantarellenergy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cantarellenergy/privacy/cantarellenergy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cantarellenergy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cantarellenergy/data-license/cantarellenergy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cantarellenergy-data-license.yml
coverage:
  detail: API documentation pages return JavaScript-rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://cantarell.energy/api-docs
  - status: 404
    url: https://cantarell.energy/en/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Cantarellenergy is a nascent energy technology firm focused on developing advanced renewable power solutions. The company emerged from the API Evangelist harvest backlog and is being profiled to uncover its API offerings, documentation, and ecosystem. While public information is limited, Cantarellenergy aims to innovate in sustainable energy generation, storage, and distribution, targeting both commercial and residential markets. The profiling effort will track the discovery of its web presence, API specifications, and related developer resources as they become available.
image: https://cantarell.energy/opengraph-image
layout: provider
modified: '2026-10-06'
name: Cantarellenergy
nav: Providers
network: true
overview: Cantarellenergy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Technology, Startups, and Cleantech.
random_paper: 0
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.2
      score: 16.6
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cantarellenergy/cantarellenergy-2026-11-03T123143.png
security:
- kind: domain-security
  name: Cantarellenergy Domain Security
  slug: cantarellenergy-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Cantarellenergy Vulnerability Disclosure
  slug: cantarellenergy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cantarellenergy
tags:
- Energy
- Renewables
- Technology
- Startups
- Cleantech
- Company
website: https://cantarell.energy
---
