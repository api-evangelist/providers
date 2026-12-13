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
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-12'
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
artifact_total: 5
common:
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
  url: https://dev.cars4me.ru/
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
layout: provider
modified: '2026-12-10'
name: Cars4Me
nav: Providers
network: true
overview: 'Cars4Me is listed with 1 API on the [APIs.io](https://apis.io/) network: Read-Only API. Tagged areas include Company, Car Rental, Russia, Irkutsk, and Self-Drive.


  The Cars4Me catalog on APIs.io includes 1 Spectral governance ruleset.


  Cars4Me''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 11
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
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 27.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 48.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Cars4Me Domain Security
  slug: cars4me-ru-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cars4me-ru
tags:
- Company
- Car Rental
- Russia
- Irkutsk
- Self-Drive
website: https://cars4me.ru
---
