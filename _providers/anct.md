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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ANCT Agentic Access
  operation_count: 23
  slug: anct-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Aides API from ANCT — 9 operation(s) for aides.
  name: ANCT Aides API
  slug: anct-aides-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Connexion API from ANCT — 1 operation(s) for connexion.
  name: ANCT Connexion API
  slug: anct-connexion-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Mots clés (obsolete) API from ANCT — 2 operation(s) for mots clés (obsolete).
  name: ANCT Mots clés (obsolete) API
  slug: anct-mots-cl-s-obsolete-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Périmètres API from ANCT — 4 operation(s) for périmètres.
  name: ANCT Périmètres API
  slug: anct-p-rim-tres-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Porteurs d'aides API from ANCT — 2 operation(s) for porteurs d'aides.
  name: ANCT Porteurs d'aides API
  slug: anct-porteurs-d-aides-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Programmes d'aide API from ANCT — 1 operation(s) for programmes d'aide.
  name: ANCT Programmes d'aide API
  slug: anct-programmes-d-aide-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Thématiques API from ANCT — 2 operation(s) for thématiques.
  name: ANCT Thématiques API
  slug: anct-th-matiques-api
- baseURL: https://aides-territoires.beta.gouv.fr
  baseurl_source: declared
  description: The Types de projet API from ANCT — 2 operation(s) for types de projet.
  name: ANCT Types de projet API
  slug: anct-types-de-projet-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/anct/capabilities/anct-capability-edges.yml
  title: ANCT Business Capability Map
  type: CapabilityMap
  url: capabilities/anct-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://anct.gouv.fr/security-policy
- group: docs
  title: ''
  type: Documentation
  url: https://doc.transport.data.gouv.fr/reutilisations-des-donnees/reutilisation-des-donnees
- group: agent
  href: https://artifacts.apis.io/anct/llms/anct-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anct-llms.txt
- group: auth
  href: https://artifacts.apis.io/anct/well-known/anct-anct-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anct-anct-security.txt
- group: agent
  href: https://artifacts.apis.io/anct/agentic-access/anct-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anct-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/anct/rules/anct-rules.yml
  title: ''
  type: Spectral
  url: rules/anct-rules.yml
- group: design
  href: https://artifacts.apis.io/anct/json-ld/anct-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anct-context.jsonld
- group: design
  href: https://artifacts.apis.io/anct/vocabulary/anct-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anct-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anct/data-model/anct-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anct-data-model.yml
- group: operate
  href: https://artifacts.apis.io/anct/changelog/anct-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anct-changelog.yml
- group: design
  href: https://artifacts.apis.io/anct/conventions/anct-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anct-conventions.yml
- group: design
  href: https://artifacts.apis.io/anct/errors/anct-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anct-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anct/conformance/anct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anct-conformance.yml
- group: auth
  href: https://artifacts.apis.io/anct/well-known/anct-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anct-security.txt
- group: auth
  href: https://artifacts.apis.io/anct/well-known/anct-aides-territoires-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anct-aides-territoires-security.txt
- group: agent
  href: https://artifacts.apis.io/anct/well-known/anct-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anct-well-known.yml
- group: other
  href: https://artifacts.apis.io/anct/hosts/anct-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anct-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anct.gouv.fr/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anct.gouv.fr/politique-de-confidentialite-des-donnees
- group: start
  title: ''
  type: Login
  url: https://anct.gouv.fr/user/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.data.gouv.fr/pages/spd/reference
- group: auth
  href: https://artifacts.apis.io/anct/authentication/anct-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anct-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://agence-cohesion-territoires.gouv.fr/
- group: auth
  href: https://artifacts.apis.io/anct/security/anct-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anct-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anct/security/anct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anct-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://aides-territoires.beta.gouv.fr/blog/
- group: operate
  title: ''
  type: Support
  url: https://aides-territoires.beta.gouv.fr/contact/
created: '2026-11-24'
description: The Agence nationale de la cohésion des territoires (ANCT) is the French State agency that supports local authorities with territorial development programmes (France Services, Action Coeur de Ville, Petites villes de demain, digital inclusion). It carries the state startup Aides Territoires, whose public API exposes the national catalogue of financial and engineering aids available to local authorities, plus backers, programmes, perimeters and project references; ANCT also publishes 51 open datasets on data.gouv.fr.
json_schemas:
- name: aid-aid.item
  property_count: 42
  slug: anct-aid-aid-item
- name: aid-aid.list
  property_count: 41
  slug: anct-aid-aid-list
- name: aid.jsonld-aid.item
  property_count: 45
  slug: anct-aid-jsonld-aid-item
- name: aid.jsonld-aid.list
  property_count: 43
  slug: anct-aid-jsonld-aid-list
- name: aid_type.jsonld
  property_count: 11
  slug: anct-aid-type-jsonld
- name: aid_type
  property_count: 8
  slug: anct-aid-type
jsonld:
- class_count: 89
  name: Anct Context
  property_count: 49
  slug: anct-context
layout: provider
modified: '2026-11-24'
name: ANCT
nav: Providers
network: true
overview: 'ANCT publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Aides API, Connexion API, Mots clés (obsolete) API, and 5 more. Tagged areas include Company, Government, France, Public Sector, and Local Government.


  The ANCT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ANCT''s developer surface includes documentation, changelog, API reference, authentication, engineering blog, support, and 22 more developer resources.'
plans:
- name: ANCT Plans Pricing
  plan_count: 0
  slug: anct-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: ANCT Rate Limits
  slug: anct-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ANCT API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 5
  slug: anct-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 34.9
    discoverability: 80.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anct/anct-2026-12-08T192228.png
security:
- kind: authentication
  name: ANCT Authentication
  slug: anct-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ANCT Domain Security
  slug: anct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ANCT Vulnerability Disclosure
  slug: anct-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: anct
tags:
- Company
- Government
- France
- Public Sector
- Local Government
- Grants
- Open Data
website: https://agence-cohesion-territoires.gouv.fr/
---
