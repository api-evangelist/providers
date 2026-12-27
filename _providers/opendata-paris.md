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
- description: Provides access to Paris open data sets via the API console.
  name: Open Data API
  slug: open-data-api
artifact_total: 3
common:
- group: start
  title: ''
  type: Login
  url: https://opendata.paris.fr/pages/home/login
- group: auth
  href: https://artifacts.apis.io/opendata-paris/security/opendata-paris-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opendata-paris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opendata-paris/well-known/opendata-paris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opendata-paris-security.txt
- group: agent
  href: https://artifacts.apis.io/opendata-paris/well-known/opendata-paris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opendata-paris-well-known.yml
- group: auth
  href: https://artifacts.apis.io/opendata-paris/security/opendata-paris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opendata-paris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opendata-paris/security/opendata-paris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendata-paris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.paris.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://opendata.paris.fr/api-console/explore/v2.1/
- group: docs
  title: ''
  type: APIReference
  url: https://opendata.paris.fr/api/explore/v2.1/swagger.json
- group: start
  title: ''
  type: GettingStarted
  url: https://opendata.paris.fr/pages/home/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opendata.paris.fr/terms/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opendata.paris.fr/terms/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/opendata-paris/terms/opendata-paris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opendata-paris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opendata-paris/privacy/opendata-paris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/opendata-paris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/opendata-paris/eligibility/opendata-paris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opendata-paris-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opendata-paris/ai-preferences/opendata-paris-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opendata-paris-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opendata-paris/data-license/opendata-paris-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opendata-paris-data-license.yml
coverage:
  checked: 2026-09-21
  detail: API documentation provides only a Swagger UI without a downloadable OpenAPI spec.
  evidence:
  - status: 404
    url: https://opendata.paris.fr/api/explore/v2.1/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-21'
description: Paris Open Data provides open public data from the City of Paris, offering datasets across themes such as administration, finance, culture, environment, mobility, and urban planning. The portal enables search, download, and reuse of data for citizens, developers, and researchers, fostering transparency and innovation.
layout: provider
modified: '2026-09-21'
name: Paris Open Data
nav: Providers
network: true
overview: 'Paris Open Data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Data, Government, Transparency, and Paris.


  Paris Open Data''s developer surface includes documentation, API reference, getting-started guide, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 22.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opendata-paris/opendata-paris-2026-10-11T112040.png
security:
- kind: domain-security
  name: Paris Open Data Domain Security
  slug: opendata-paris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paris Open Data Vulnerability Disclosure
  slug: opendata-paris-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: opendata-paris
tags:
- Company
- Open Data
- Government
- Transparency
- Paris
website: https://opendata.paris.fr/
---
