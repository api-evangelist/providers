---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Klaro Cards providing access to business rules and reference data.
  name: Klaro Cards API
  slug: api
- baseURL: https://yourproject.klaro.cards
  baseurl_source: declared
  description: 'Klaro Cards API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Klaro Cards API
  slug: klaro-cards-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/klaro-cards/plans/klaro-cards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klaro-cards-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/klaro-cards/rules/klaro-cards-rules.yml
  title: ''
  type: Spectral
  url: rules/klaro-cards-rules.yml
- group: design
  href: https://artifacts.apis.io/klaro-cards/json-ld/klaro-cards-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klaro-cards-context.jsonld
- group: design
  href: https://artifacts.apis.io/klaro-cards/vocabulary/klaro-cards-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klaro-cards-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klaro-cards/data-model/klaro-cards-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klaro-cards-data-model.yml
- group: design
  href: https://artifacts.apis.io/klaro-cards/conformance/klaro-cards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klaro-cards-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klaro-cards/llms/klaro-cards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klaro-cards-llms.txt
- group: other
  href: https://artifacts.apis.io/klaro-cards/hosts/klaro-cards-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klaro-cards-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.klaro.cards/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.klaro.cards/en/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.klaro.cards/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.klaro.cards/en/blog
- group: auth
  href: https://artifacts.apis.io/klaro-cards/security/klaro-cards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klaro-cards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.klaro.cards/en/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented API hosts.
  evidence:
  - status: 404
    url: https://api.klaro.cards/openapi.json
  - status: 404
    url: https://api.klaro.cards/openapi.yaml
  - status: 404
    url: https://api.klaro.cards/swagger.json
  - status: 404
    url: https://api.klaro.cards/v1/openapi.json
  - status: 404
    url: https://api.klaro.cards/api-docs
  - status: 404
    url: https://api.klaro.cards/docs
  - status: 404
    url: https://api.klaro.cards/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Klaro Cards is the operational hub for small and medium businesses, providing a centralized place for business rules, reference data, and real‑time file state. It connects to existing tools, streamlining processes without adding complexity, and is hosted in Europe for compliance and data protection.
image: https://www.klaro.cards/images/networks/klaro_cards_opengraph_en.png
json_schemas:
- name: PostWYourSlugHereRequest
  property_count: 1
  slug: klaro-cards-post-wyour-slug-here-request
jsonld:
- class_count: 1
  name: Klaro Cards Context
  property_count: 1
  slug: klaro-cards-context
layout: provider
modified: '2026-11-13'
name: Klaro Cards
nav: Providers
network: true
overview: 'Klaro Cards is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Small Business, and Europe.


  The Klaro Cards catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klaro Cards'' developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Klaro Cards Plans Pricing
  plan_count: 4
  slug: klaro-cards-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Klaro Cards API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: klaro-cards-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 23.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klaro-cards/klaro-cards-2026-12-08T222949.png
security:
- kind: domain-security
  name: Klaro Cards Domain Security
  slug: klaro-cards-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klaro-cards
tags:
- Company
- Software-as-a-Service
- Small Business
- Europe
website: https://www.klaro.cards/en/
---
