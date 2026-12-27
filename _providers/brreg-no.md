---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Brønnøysundregistrene Agentic Access
  operation_count: 49
  slug: brreg-no-agentic-access
  summary_line: 49 operations · 1 acting
api_count: 2
apis:
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 1
  description: Operasjoner mot enhetsregisteret for hovedenheter
  name: Brønnøysundregistrene Enheter API
  slug: brreg-no-enheter-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 3
  description: Operasjoner mot frivillighetsregisteret.
  name: Brønnøysundregistrene Frivillighetsregisteret API
  slug: brreg-no-frivillighetsregisteret-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 1
  description: Generelle endepunkt
  name: Brønnøysundregistrene Generelt API
  slug: brreg-no-generelt-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 1
  description: Operasjoner mot kommuner i enhetsregisteret
  name: Brønnøysundregistrene Kommuner API
  slug: brreg-no-kommuner-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  description: The Kopi av årsregnskap API from Brønnøysundregistrene — 2 operation(s) for kopi av årsregnskap.
  name: Brønnøysundregistrene Kopi av årsregnskap API
  slug: brreg-no-kopi-av-rsregnskap-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  description: Operasjoner mot matrikkelenheter i enhetsregisteret
  name: Brønnøysundregistrene Matrikkelenheter API
  slug: brreg-no-matrikkelenheter-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  description: The Mellombalanse API from Brønnøysundregistrene — 2 operation(s) for mellombalanse.
  name: Brønnøysundregistrene Mellombalanse API
  slug: brreg-no-mellombalanse-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 3
  description: Operasjoner mot opppdateringer i enhetsregisteret
  name: Brønnøysundregistrene Oppdateringer API
  slug: brreg-no-oppdateringer-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 3
  description: Operasjoner mot organisasjonsformer i enhetsregisteret
  name: Brønnøysundregistrene Organisasjonsformer API
  slug: brreg-no-organisasjonsformer-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  description: Operasjoner mot partiregisteret
  name: Brønnøysundregistrene Partiregisteret API
  slug: brreg-no-partiregisteret-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 0
  description: the regnskapsregisteret API
  name: Brønnøysundregistrene Regnskapsregisteret API
  slug: brreg-no-regnskapsregisteret-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 3
  description: 'Noen endepunkt for uthenting av roller er beskyttet av autentisering mot maskinporten. ### Scopes Ulike endepunkter krever ulike scopes: #### Rolleutskrift-endepunktet Endepunktet [/autorisert-api/per'
  name: Brønnøysundregistrene Roller API
  slug: brreg-no-roller-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  description: the statistikk API
  name: Brønnøysundregistrene Statistikk API
  slug: brreg-no-statistikk-api
- baseURL: https://data.brreg.no
  baseurl_source: declared
  conformant_ops: 1
  description: Operasjoner mot enhetsregisteret for underenheter
  name: Brønnøysundregistrene Underenheter API
  slug: brreg-no-underenheter-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/brreg-no/capabilities/brreg-no-capability-edges.yml
  title: Brønnøysundregistrene Business Capability Map
  type: CapabilityMap
  url: capabilities/brreg-no-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/brreg-no/changelog/brreg-no-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brreg-no-changelog.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/conventions/brreg-no-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brreg-no-conventions.yml
- group: auth
  href: https://artifacts.apis.io/brreg-no/scopes/brreg-no-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brreg-no-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://data.brreg.no/enhetsregisteret/api/docs/index.html#section/Versjonering
- group: design
  href: https://artifacts.apis.io/brreg-no/lifecycle/brreg-no-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brreg-no-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/brreg-no/agentic-access/brreg-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brreg-no-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/rules/brreg-no-rules.yml
  title: ''
  type: Spectral
  url: rules/brreg-no-rules.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/json-ld/brreg-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brreg-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/brreg-no/vocabulary/brreg-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brreg-no-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/data-model/brreg-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brreg-no-data-model.yml
- group: auth
  href: https://artifacts.apis.io/brreg-no/security/brreg-no-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brreg-no-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/errors/brreg-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brreg-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brreg-no/conformance/brreg-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brreg-no-conformance.yml
- group: auth
  href: https://artifacts.apis.io/brreg-no/well-known/brreg-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brreg-no-security.txt
- group: agent
  href: https://artifacts.apis.io/brreg-no/well-known/brreg-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brreg-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/brreg-no/hosts/brreg-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brreg-no-hosts.yml
- group: auth
  href: https://artifacts.apis.io/brreg-no/authentication/brreg-no-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brreg-no-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.brreg.no/
- group: auth
  href: https://artifacts.apis.io/brreg-no/security/brreg-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brreg-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brreg-no/security/brreg-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brreg-no-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://data.brreg.no/enhetsregisteret/api/docs/index.html
created: '2026-11-10'
description: Brønnøysundregistrene (the Brønnøysund Register Centre) is the Norwegian government agency that operates the national registers, including the Central Coordinating Register for Legal Entities (Enhetsregisteret), the Register of Company Accounts (Regnskapsregisteret) and the Register of Non-Profit Organisations (Frivillighetsregisteret). It publishes open, unauthenticated REST APIs on data.brreg.no for searching legal entities, sub-units, roles, update feeds and annual accounts, plus an authorised API for restricted data.
json_schemas:
- name: Enhet
  property_count: 64
  slug: brreg-no-enhet
- name: Mellombalanse
  property_count: 2
  slug: brreg-no-mellombalanse
- name: OppdateringerEnheter
  property_count: 3
  slug: brreg-no-oppdateringer-enheter
- name: OppdateringerUnderenheter
  property_count: 3
  slug: brreg-no-oppdateringer-underenheter
- name: Regnskap
  property_count: 14
  slug: brreg-no-regnskap
- name: Root
  property_count: 1
  slug: brreg-no-root
- name: StreamingResponseBody
  property_count: 0
  slug: brreg-no-streaming-response-body
- name: Underenhet
  property_count: 30
  slug: brreg-no-underenhet
- name: Underenheter
  property_count: 3
  slug: brreg-no-underenheter
jsonld:
- class_count: 90
  name: Brreg No Context
  property_count: 225
  slug: brreg-no-context
layout: provider
modified: '2026-11-10'
name: Brønnøysundregistrene
nav: Providers
network: true
overview: 'Brønnøysundregistrene publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Enheter API, Frivillighetsregisteret API, Generelt API, and 11 more. Tagged areas include Government, Business Registry, Open Data, Norway, and Company Data.


  The Brønnøysundregistrene catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Brønnøysundregistrene''s developer surface includes changelog, authentication, documentation, and 19 more developer resources.'
plans:
- name: Brønnøysundregistrene Plans Pricing
  plan_count: 0
  slug: brreg-no-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Brønnøysundregistrene Rate Limits
  slug: brreg-no-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Brønnøysundregistrene API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 10
  slug: brreg-no-rules
scopes:
- name: Brønnøysundregistrene Scopes
  scope_count: 1
  slug: brreg-no-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.26
      facet: regulatory
      mean: 13.3
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Brønnøysundregistrene Authentication
  slug: brreg-no-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Brønnøysundregistrene Domain Security
  slug: brreg-no-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Brønnøysundregistrene Vulnerability Disclosure
  slug: brreg-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brreg-no
tags:
- Government
- Business Registry
- Open Data
- Norway
- Company Data
- Public Sector
- Financial Statements
website: https://www.brreg.no/
---
