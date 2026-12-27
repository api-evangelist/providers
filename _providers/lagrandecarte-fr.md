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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: La Grande Carte Agentic Access
  operation_count: 12
  slug: lagrandecarte-fr-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: Geocoding through the Base Adresse Nationale.
  name: La Grande Carte Adresses API
  slug: lagrandecarte-fr-adresses-api
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: ~35 000 communes, overseas included.
  name: La Grande Carte Communes API
  slug: lagrandecarte-fr-communes-api
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: 101 départements — metropolitan France, Corsica and the five overseas départements (971–974, 976).
  name: La Grande Carte Départements API
  slug: lagrandecarte-fr-departements-api
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: 94.6 M cadastral parcels.
  name: La Grande Carte Parcelles API
  slug: lagrandecarte-fr-parcelles-api
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: 18 régions.
  name: La Grande Carte Régions API
  slug: lagrandecarte-fr-regions-api
- baseURL: https://lagrandecarte.fr
  baseurl_source: declared
  description: Discovery, no key required.
  name: La Grande Carte Service API
  slug: lagrandecarte-fr-service-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/lagrandecarte-fr/agentic-access/lagrandecarte-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lagrandecarte-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/rules/lagrandecarte-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/lagrandecarte-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/json-ld/lagrandecarte-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lagrandecarte-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/vocabulary/lagrandecarte-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lagrandecarte-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lagrandecarte-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/data-model/lagrandecarte-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lagrandecarte-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/errors/lagrandecarte-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lagrandecarte-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lagrandecarte-fr/conformance/lagrandecarte-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lagrandecarte-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lagrandecarte-fr/llms/lagrandecarte-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lagrandecarte-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/lagrandecarte-fr/well-known/lagrandecarte-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lagrandecarte-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/lagrandecarte-fr/hosts/lagrandecarte-fr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lagrandecarte-fr-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lagrandecarte.fr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lagrandecarte.fr/privacy
- group: auth
  href: https://artifacts.apis.io/lagrandecarte-fr/authentication/lagrandecarte-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lagrandecarte-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lagrandecarte-fr/security/lagrandecarte-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lagrandecarte-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lagrandecarte.fr
- group: docs
  title: ''
  type: Documentation
  url: https://lagrandecarte.fr/api-doc
created: '2026-12-21'
description: La Grande Carte provides public read‑only access to French open data, including regions, departments, communes, cadastral parcels, property valuation (DVF), energy performance (DPE), risk data and INSEE statistics. The API follows OpenAPI 3.1, offers 12 endpoints under /api/v1/, and requires a free X‑API‑Key for higher‑quota plans. Data is licensed under Etalab Licence Ouverte 2.0, allowing commercial reuse with attribution.
image: https://lagrandecarte.fr/og-default.png
jsonld:
- class_count: 10
  name: Lagrandecarte Fr Context
  property_count: 140
  slug: lagrandecarte-fr-context
layout: provider
modified: '2026-12-21'
name: La Grande Carte
nav: Providers
network: true
overview: 'La Grande Carte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Adresses API, Communes API, Départements API, and 3 more. Tagged areas include Company, Open Data, France, Geospatial, and Real Estate.


  The La Grande Carte catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  La Grande Carte''s developer surface includes authentication, documentation, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: La Grande Carte API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 3
  slug: lagrandecarte-fr-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 13.3
      score: 22.0
      weight: 0.15
    base: 36.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 65.0
    developer_ergonomics: 27.2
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
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: La Grande Carte Authentication
  slug: lagrandecarte-fr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: La Grande Carte Domain Security
  slug: lagrandecarte-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: lagrandecarte-fr-getting-started
  url: https://artifacts.apis.io/lagrandecarte-fr/skills/lagrandecarte-fr-getting-started.md
slug: lagrandecarte-fr
tags:
- Company
- Open Data
- France
- Geospatial
- Real Estate
- Environment
website: https://lagrandecarte.fr
---
