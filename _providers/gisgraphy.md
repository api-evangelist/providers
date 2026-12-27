---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public web services for geocoding, reverse geocoding, address parsing, nearby search, and POI data.
  name: Gisgraphy API
  slug: gisgraphy-api-2
- description: 'Gisgraphy API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-28); not the provider''s own document.'
  name: Gisgraphy API
  slug: gisgraphy-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/gisgraphy/rate-limits/gisgraphy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gisgraphy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gisgraphy/plans/gisgraphy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gisgraphy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gisgraphy/rules/gisgraphy-rules.yml
  title: ''
  type: Spectral
  url: rules/gisgraphy-rules.yml
- group: design
  href: https://artifacts.apis.io/gisgraphy/vocabulary/gisgraphy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gisgraphy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gisgraphy/conformance/gisgraphy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gisgraphy-conformance.yml
- group: other
  href: https://artifacts.apis.io/gisgraphy/hosts/gisgraphy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gisgraphy-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gisgraphy.com/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gisgraphy.com/privacy.php
- group: auth
  href: https://artifacts.apis.io/gisgraphy/security/gisgraphy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gisgraphy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gisgraphy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gisgraphy.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.gisgraphy.com/webservices/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gisgraphy.com/documentation/user-guide.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gisgraphy
- group: commercial
  href: https://artifacts.apis.io/gisgraphy/terms/gisgraphy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gisgraphy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gisgraphy/privacy/gisgraphy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gisgraphy-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/gisgraphy/data-license/gisgraphy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gisgraphy-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: The public web services are documented, but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 404
    url: https://services.gisgraphy.com/geocoding/?address=paris&format=json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Gisgraphy provides open‑source geocoding and location services, offering web APIs for geocoding, reverse geocoding, address parsing, nearby place search, autocompletion, and access to extensive address and POI databases derived from Geonames and OpenStreetMap. The platform can be self‑hosted or accessed via free public web services, supporting developers building mapping, logistics, travel, and location‑aware applications.
image: https://www.gisgraphy.com/images/logos/logo_48.png
layout: provider
modified: '2026-10-28'
name: Gisgraphy
nav: Providers
network: true
overview: 'Gisgraphy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geocoding, Geolocation, Open Source, and Maps.


  The Gisgraphy catalog on APIs.io includes 1 Spectral governance ruleset.


  Gisgraphy''s developer surface includes documentation, API reference, getting-started guide, and 14 more developer resources.'
plans:
- name: Gisgraphy Plans Pricing
  plan_count: 5
  slug: gisgraphy-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Gisgraphy Rate Limits
  slug: gisgraphy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Gisgraphy API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: gisgraphy-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.27
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.8
    catalog_earned_first_party: 24.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gisgraphy/gisgraphy-2026-11-03T132824.png
security:
- kind: authentication
  name: Gisgraphy Authentication
  slug: gisgraphy-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Gisgraphy Domain Security
  slug: gisgraphy-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gisgraphy
tags:
- Company
- Geocoding
- Geolocation
- Open Source
- Maps
website: https://gisgraphy.com/
---
