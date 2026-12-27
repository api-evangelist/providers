---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Astroletra Agentic Access
  operation_count: 2
  slug: astroletra-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.astroletra.com
  baseurl_source: declared
  description: Free, keyless public API from Astroletra. One GET returns the sky for a date and IANA time zone in JSON (Moon phase and sign, exact aspects with local time, retrograde planets and the next lunation, c
  name: API del cielo de Astroletra (Astroletra Sky API)
  slug: astroletra-sky-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/astroletra-com/agentic-access/astroletra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/astroletra-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/astroletra-com/rate-limits/astroletra-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astroletra-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astroletra-com/plans/astroletra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astroletra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/conventions/astroletra-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astroletra-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/errors/astroletra-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/astroletra-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/errors/astroletra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/astroletra-com-problem-types.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://astroletra.com/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://astroletra.com/privacidad/
- group: company
  title: ''
  type: Blog
  url: https://astroletra.com/blog/
- group: design
  href: https://artifacts.apis.io/astroletra-com/rules/astroletra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/astroletra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/json-ld/astroletra-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/astroletra-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/astroletra-com/vocabulary/astroletra-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/astroletra-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/astroletra-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/data-model/astroletra-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/astroletra-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/astroletra-com/security/astroletra-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/astroletra-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/astroletra-com/conformance/astroletra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/astroletra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/astroletra-com/llms/astroletra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astroletra-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/astroletra-com/well-known/astroletra-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/astroletra-com-security.txt
- group: agent
  href: https://artifacts.apis.io/astroletra-com/well-known/astroletra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astroletra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/astroletra-com/hosts/astroletra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astroletra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/astroletra-com/vendors/astroletra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astroletra-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/astroletra-com/security/astroletra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astroletra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astroletra-com/security/astroletra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astroletra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://astroletra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://astroletra.com/datos/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://astroletra.com/datos/api/
- group: operate
  title: ''
  type: Support
  url: https://astroletra.com/contacto/
- group: docs
  title: ''
  type: APIReference
  url: https://astroletra.com/datos/api/
created: '2026-11-10'
description: Astroletra es un portal gratuito de horóscopo en castellano para España y Latinoamérica. Calcula cada día la Luna, los aspectos y los retrógrados con efemérides de la NASA (JPL DE440) y publica horóscopos con horas en Madrid, Ciudad de México y Buenos Aires. Lo hacen David y Christian, una redacción de dos personas con más de 15 años de experiencia en astrología.
image: https://astroletra.com/img/og/portada-2026-11-10-16x9.jpg
json_schemas:
- name: ActividadSolar
  property_count: 15
  slug: astroletra-com-actividad-solar
- name: Cielo
  property_count: 14
  slug: astroletra-com-cielo
- name: GetApiV1CieloResponse
  property_count: 8
  slug: astroletra-com-get-api-v1-cielo-response
- name: GetApiV1DatosLunacionesCsvResponse
  property_count: 1
  slug: astroletra-com-get-api-v1-datos-lunaciones-csv-response
jsonld:
- class_count: 2
  name: Astroletra Com Context
  property_count: 9
  slug: astroletra-com-context
layout: provider
modified: '2026-12-03'
name: Astroletra
nav: Providers
network: true
overview: 'Astroletra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: API del cielo de Astroletra (Astroletra Sky API). Tagged areas include Company, Astrology, Horoscope, Moon Phase, and Open Data.


  The Astroletra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Astroletra''s developer surface includes engineering blog, documentation, support, API reference, and 24 more developer resources.'
plans:
- name: Astroletra Plans Pricing
  plan_count: 1
  slug: astroletra-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Astroletra Rate Limits
  slug: astroletra-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Astroletra API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: astroletra-com-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 44.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/astroletra-com/astroletra-com-2026-12-08T193114.png
security:
- kind: domain-security
  name: Astroletra Domain Security
  slug: astroletra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Astroletra Vulnerability Disclosure
  slug: astroletra-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: get-cielo
  slug: astroletra-com-get-cielo
  url: https://artifacts.apis.io/astroletra-com/skills/astroletra-com-get-cielo.md
- name: astroletra-sky-of-the-day
  slug: astroletra-com-sky-of-the-day
  url: https://artifacts.apis.io/astroletra-com/skills/astroletra-com-sky-of-the-day.md
slug: astroletra-com
tags:
- Company
- Astrology
- Horoscope
- Moon Phase
- Open Data
- Spanish
website: https://astroletra.com/
---
