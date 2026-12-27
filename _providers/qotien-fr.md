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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Qotien Agentic Access
  operation_count: 40
  slug: qotien-fr-agentic-access
  summary_line: 40 operations · 39 acting
api_count: 1
apis:
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The découverte API from Qotien — 2 operation(s) for découverte.
  name: Qotien Découverte API
  slug: qotien-fr-d-couverte-api
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The fiscal API from Qotien — 16 operation(s) for fiscal.
  name: Qotien Fiscal API
  slug: qotien-fr-fiscal-api
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The qotien API from Qotien — 1 operation(s) for qotien.
  name: Qotien Qotien API
  slug: qotien-fr-qotien-api
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The referentiel API from Qotien — 3 operation(s) for referentiel.
  name: Qotien Referentiel API
  slug: qotien-fr-referentiel-api
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The retraite API from Qotien — 10 operation(s) for retraite.
  name: Qotien Retraite API
  slug: qotien-fr-retraite-api
- baseURL: https://app.qotien.fr
  baseurl_source: declared
  description: The simulateurs API from Qotien — 8 operation(s) for simulateurs.
  name: Qotien Simulateurs API
  slug: qotien-fr-simulateurs-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/qotien-fr/agentic-access/qotien-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qotien-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qotien-fr/rules/qotien-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/qotien-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/qotien-fr/json-ld/qotien-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qotien-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/qotien-fr/vocabulary/qotien-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qotien-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qotien-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qotien-fr/data-model/qotien-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qotien-fr-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://qotien.fr/politique-confidentialite-b2c
- group: design
  href: https://artifacts.apis.io/qotien-fr/errors/qotien-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qotien-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qotien-fr/conformance/qotien-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qotien-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qotien-fr/llms/qotien-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qotien-fr-llms.txt
- group: auth
  href: https://artifacts.apis.io/qotien-fr/well-known/qotien-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qotien-fr-security.txt
- group: auth
  href: https://artifacts.apis.io/qotien-fr/well-known/qotien-fr-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qotien-fr-app-security.txt
- group: agent
  href: https://artifacts.apis.io/qotien-fr/well-known/qotien-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qotien-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/qotien-fr/hosts/qotien-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qotien-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/qotien-fr/vendors/qotien-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qotien-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qotien-fr/security/qotien-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qotien-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qotien-fr/security/qotien-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qotien-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qotien.fr/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qotien.fr/developpeurs/
- group: docs
  title: ''
  type: Documentation
  url: https://qotien.fr/developpeurs/
- group: docs
  title: ''
  type: APIReference
  url: https://qotien.fr/developpeurs/
- group: commercial
  title: ''
  type: Pricing
  url: https://qotien.fr/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qotien.fr/cgu-api
created: '2026-11-22'
description: Qotien is a French SaaS company offering a CGP (Conseil en Gestion de Patrimoine) software solution. It provides simulation tools for investment funds (IFI), retirement plans (PER), and other financial planning services. The platform targets financial advisors and their clients, enabling detailed scenario modeling and portfolio analysis.
json_schemas:
- name: Envelope
  property_count: 10
  slug: qotien-fr-envelope
jsonld:
- class_count: 1
  name: Qotien Fr Context
  property_count: 10
  slug: qotien-fr-context
layout: provider
modified: '2026-11-22'
name: Qotien
nav: Providers
network: true
overview: 'Qotien publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Découverte API, Fiscal API, Qotien API, and 3 more. Tagged areas include Finance, Software-as-a-Service, CGP, Investment, and Retirement.


  The Qotien catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qotien''s developer surface includes documentation, API reference, pricing, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Qotien API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: qotien-fr-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 27.3
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Qotien Domain Security
  slug: qotien-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qotien Vulnerability Disclosure
  slug: qotien-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: qotien-fr-calc-income-tax-flow
  slug: qotien-fr-calc-income-tax-flow
  url: https://artifacts.apis.io/qotien-fr/skills/qotien-fr-calc-income-tax-flow.md
slug: qotien-fr
tags:
- Finance
- Software-as-a-Service
- CGP
- Investment
- Retirement
website: https://qotien.fr/
---
