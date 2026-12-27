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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cars4Me Agentic Access
  operation_count: 2
  slug: cars4me-ru-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://cars4me.ru/
  baseurl_source: declared
  description: Read‑only public API providing vehicle catalog and quote information.
  name: Cars4Me Read-Only API
  slug: cars4me-read-only-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/cars4me-ru/json-ld/cars4me-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cars4me-ru-context.jsonld
- group: agent
  href: https://artifacts.apis.io/cars4me-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cars4me-ru/vocabulary/cars4me-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cars4me-ru-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cars4me-ru/data-model/cars4me-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cars4me-ru-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cars4me-ru/agentic-access/cars4me-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cars4me-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cars4me-ru/rules/cars4me-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/cars4me-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/cars4me-ru/errors/cars4me-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cars4me-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cars4me-ru/conformance/cars4me-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cars4me-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cars4me-ru/llms/cars4me-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cars4me-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/cars4me-ru/well-known/cars4me-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cars4me-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/cars4me-ru/hosts/cars4me-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cars4me-ru-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cars4me.ru/cars4me-about-us/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cars4me.ru/developers/en/
- group: auth
  href: https://artifacts.apis.io/cars4me-ru/security/cars4me-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cars4me-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cars4me.ru
- group: docs
  title: ''
  type: Documentation
  url: https://cars4me.ru/ai/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://cars4me.ru/ai/openapi.json
created: '2026-12-10'
description: Cars4Me is a car rental service based in Irkutsk, Russia, offering self‑drive vehicle rentals without a driver. The company has operated since 2009 and provides an online catalog of available cars, dated availability, and itemized rental cost estimates in Russian rubles, with deposits handled separately. Its public read‑only API supplies vehicle listings and pricing information via GET requests, documented in an OpenAPI 3.1 specification.
image: https://cars4me.ru/wp-content/plugins/cars4me-video-schema/assets/winter-v2/hero-winter-wide-1600.webp
json_schemas:
- name: QuoteEnvelope
  property_count: 0
  slug: cars4me-ru-quote-envelope
jsonld:
- class_count: 9
  name: Cars4Me Ru Context
  property_count: 59
  slug: cars4me-ru-context
layout: provider
modified: '2026-12-10'
name: Cars4Me
nav: Providers
network: true
overview: 'Cars4Me is listed with 1 API on the [APIs.io](https://apis.io/) network: Read-Only API. Tagged areas include Company, Car Rental, Russia, Irkutsk, and Self-Drive.


  The Cars4Me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cars4Me''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Cars4Me API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: cars4me-ru-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 30.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Cars4Me Domain Security
  slug: cars4me-ru-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: catalog
  slug: cars4me-ru-catalog-skill
  url: https://artifacts.apis.io/cars4me-ru/skills/cars4me-ru-catalog-skill.md
- name: catalog
  slug: cars4me-ru-catalog
  url: https://artifacts.apis.io/cars4me-ru/skills/cars4me-ru-catalog.md
slug: cars4me-ru
tags:
- Company
- Car Rental
- Russia
- Irkutsk
- Self-Drive
website: https://cars4me.ru
---
