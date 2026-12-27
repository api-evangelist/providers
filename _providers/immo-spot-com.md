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
    error_semantics: derived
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API d'Immo Spot donnant accès aux données immobilières françaises agrégées depuis les sources officielles.
  name: Immo Spot API
  slug: immo-spot-api
- baseURL: /api/v1
  baseurl_source: declared
  description: API d'Immo Spot donnant accès aux données immobilières françaises agrégées depuis les sources officielles (DGFiP, ADEME, Etalab, Géorisques…). Toutes les routes nécessitent une authentification (Beare
  name: Immo Spot API API
  slug: immo-spot-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/immo-spot-com/rules/immo-spot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/immo-spot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/immo-spot-com/json-ld/immo-spot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immo-spot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/immo-spot-com/vocabulary/immo-spot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immo-spot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/immo-spot-com/conformance/immo-spot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immo-spot-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/immo-spot-com/data-model/immo-spot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immo-spot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/immo-spot-com/errors/immo-spot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/immo-spot-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/immo-spot-com/llms/immo-spot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immo-spot-com-llms.txt
- group: other
  href: https://artifacts.apis.io/immo-spot-com/hosts/immo-spot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immo-spot-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://immo-spot.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://immo-spot.com/api-reference
- group: auth
  href: https://artifacts.apis.io/immo-spot-com/security/immo-spot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immo-spot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immo-spot.com/
created: '2026-11-12'
description: 'immo-spot-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://immo-spot.com/images/immo-spot-cover.jpg
json_schemas:
- name: AuditEnergetique
  property_count: 27
  slug: immo-spot-com-audit-energetique
- name: Batiment
  property_count: 25
  slug: immo-spot-com-batiment
- name: Dpe
  property_count: 28
  slug: immo-spot-com-dpe
- name: Etablissement
  property_count: 19
  slug: immo-spot-com-etablissement
- name: Friche
  property_count: 28
  slug: immo-spot-com-friche
- name: Permis
  property_count: 22
  slug: immo-spot-com-permis
jsonld:
- class_count: 64
  name: Immo Spot Com Context
  property_count: 427
  slug: immo-spot-com-context
layout: provider
modified: '2026-11-12'
name: immo-spot-com
nav: Providers
network: true
overview: 'immo-spot-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Immo Spot API API, and 1 more. Tagged areas include Company.


  The immo-spot-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  immo-spot-com''s developer surface includes API reference and 11 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: immo-spot-com API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 11
  slug: immo-spot-com-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 26.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.37
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 25.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/immo-spot-com/immo-spot-com-2026-12-08T220141.png
security:
- kind: domain-security
  name: immo-spot-com Domain Security
  slug: immo-spot-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: immo-spot-com
tags:
- Company
website: https://immo-spot.com/
---
