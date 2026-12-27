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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: India Numerology Agentic Access
  operation_count: 60
  slug: indianumerology-com-agentic-access
  summary_line: 60 operations · 12 acting
api_count: 1
apis:
- baseURL: https://indianumerology.com
  baseurl_source: declared
  description: Pythagorean numerology calculation API
  name: Numerology Engine API
  slug: numerology-engine-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/indianumerology-com/agentic-access/indianumerology-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indianumerology-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/indianumerology-com/rules/indianumerology-com-rules.yml
  title: ''
  type: Spectral
  url: rules/indianumerology-com-rules.yml
- group: design
  href: https://artifacts.apis.io/indianumerology-com/json-ld/indianumerology-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indianumerology-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/indianumerology-com/vocabulary/indianumerology-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indianumerology-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/indianumerology-com/data-model/indianumerology-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indianumerology-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/indianumerology-com/errors/indianumerology-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indianumerology-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indianumerology-com/conformance/indianumerology-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indianumerology-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/indianumerology-com/hosts/indianumerology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indianumerology-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indianumerology.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indianumerology.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://indianumerology.com/blog
- group: auth
  href: https://artifacts.apis.io/indianumerology-com/authentication/indianumerology-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indianumerology-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/indianumerology-com/security/indianumerology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indianumerology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indianumerology.com/
created: '2026-11-12'
description: India Numerology provides free Pythagorean numerology calculators for life path, destiny, soul urge, personality, birthday, personal year, compatibility and daily guidance. The platform offers tools for baby and business name analysis, marriage date timing, mobile and vehicle number insights, all without signup or payment.
image: https://yournumerology.com/static/favicon-512x512.png
json_schemas:
- name: CompatibilityRequest
  property_count: 4
  slug: indianumerology-com-compatibility-request
- name: ForecastRequest
  property_count: 3
  slug: indianumerology-com-forecast-request
- name: FullProfileRequest
  property_count: 2
  slug: indianumerology-com-full-profile-request
- name: MonthlyForecastRequest
  property_count: 4
  slug: indianumerology-com-monthly-forecast-request
- name: PersonalYearRequest
  property_count: 2
  slug: indianumerology-com-personal-year-request
- name: YearlyForecastRequest
  property_count: 3
  slug: indianumerology-com-yearly-forecast-request
jsonld:
- class_count: 10
  name: Indianumerology Com Context
  property_count: 16
  slug: indianumerology-com-context
layout: provider
modified: '2026-11-12'
name: India Numerology
nav: Providers
network: true
overview: 'India Numerology is listed with 1 API on the [APIs.io](https://apis.io/) network: Numerology Engine API. Tagged areas include Numerology, Calculator, Astrology, and India.


  The India Numerology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  India Numerology''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: India Numerology API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 3
  slug: indianumerology-com-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indianumerology-com/indianumerology-com-2026-12-08T220352.png
security:
- kind: authentication
  name: India Numerology Authentication
  slug: indianumerology-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: India Numerology Domain Security
  slug: indianumerology-com-domain-security
  summary_line: TLSv1.3
slug: indianumerology-com
tags:
- Numerology
- Calculator
- Astrology
- India
website: https://indianumerology.com/
---
