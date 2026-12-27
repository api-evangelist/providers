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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Firmoscop providing company verification and data lookup.
  name: Firmoscop API
  slug: firmoscop-api
- baseURL: https://firmoscop.ro
  baseurl_source: declared
  description: 'Verificarea firmelor românești, AI-native. Profil de firmă, căutare, grupuri de firme și scor de bonitate — GRATUIT din indexul propriu (ANAF, ONRC, Ministerul Finanțelor, SEAP). Verdictul complet de '
  name: Firmoscop API API
  slug: firmoscop-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/rules/firmoscop-ro-rules.yml
  title: ''
  type: Spectral
  url: rules/firmoscop-ro-rules.yml
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/json-ld/firmoscop-ro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firmoscop-ro-context.jsonld
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/vocabulary/firmoscop-ro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firmoscop-ro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/data-model/firmoscop-ro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firmoscop-ro-data-model.yml
- group: auth
  href: https://artifacts.apis.io/firmoscop-ro/security/firmoscop-ro-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/firmoscop-ro-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/errors/firmoscop-ro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firmoscop-ro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firmoscop-ro/conformance/firmoscop-ro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmoscop-ro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmoscop-ro/llms/firmoscop-ro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firmoscop-ro-llms.txt
- group: auth
  href: https://artifacts.apis.io/firmoscop-ro/well-known/firmoscop-ro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firmoscop-ro-security.txt
- group: agent
  href: https://artifacts.apis.io/firmoscop-ro/well-known/firmoscop-ro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firmoscop-ro-well-known.yml
- group: other
  href: https://artifacts.apis.io/firmoscop-ro/hosts/firmoscop-ro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmoscop-ro-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmoscop-ro/vendors/firmoscop-ro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmoscop-ro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firmoscop.ro/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://firmoscop.ro/status
- group: auth
  href: https://artifacts.apis.io/firmoscop-ro/security/firmoscop-ro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firmoscop-ro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firmoscop-ro/security/firmoscop-ro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmoscop-ro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmoscop.ro/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmoscop.ro/privacy
- group: company
  title: ''
  type: Blog
  url: https://firmoscop.ro/blog
- group: docs
  title: ''
  type: Documentation
  url: https://firmoscop.ro/developers
- group: docs
  title: ''
  type: APIReference
  url: https://firmoscop.ro/api/v1/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://firmoscop.ro/preturi
- group: operate
  title: ''
  type: Support
  url: https://firmoscop.ro/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://firmoscop.ro/openapi.json
  - status: 401
    url: https://firmoscop.ro/mcp
  - status: 200
    url: https://firmoscop.ro/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Firmoscop provides a free public service to search and verify any Romanian company. It aggregates official data from ONRC, BPI, ANAF, Ministry of Finance, SEAP and court records, offering real‑time status, insolvency, balance sheets, credit scores, ownership groups, public contracts and more. Users can query by name, CUI or J40, view financial indicators, monitor partners, and access a natural‑language interface. The platform also offers API and MCP integrations for AI agents to automate company checks.
image: https://firmoscop.ro/og/default.png?v=3
json_schemas:
- name: CompanyProfile
  property_count: 29
  slug: firmoscop-ro-company-profile
- name: Connections
  property_count: 7
  slug: firmoscop-ro-connections
- name: FinancialYear
  property_count: 10
  slug: firmoscop-ro-financial-year
- name: StatBucket
  property_count: 9
  slug: firmoscop-ro-stat-bucket
- name: SuggestHit
  property_count: 7
  slug: firmoscop-ro-suggest-hit
- name: VerifyReport
  property_count: 7
  slug: firmoscop-ro-verify-report
jsonld:
- class_count: 21
  name: Firmoscop Ro Context
  property_count: 108
  slug: firmoscop-ro-context
layout: provider
modified: '2026-11-08'
name: Firmoscop
nav: Providers
network: true
overview: 'Firmoscop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Finance, Data, Romania, and Business.


  The Firmoscop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firmoscop''s developer surface includes engineering blog, documentation, API reference, pricing, support, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Firmoscop API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 7
  slug: firmoscop-ro-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 38.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 43.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: domain-security
  name: Firmoscop Domain Security
  slug: firmoscop-ro-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Firmoscop Vulnerability Disclosure
  slug: firmoscop-ro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: firmoscop-ro
tags:
- Finance
- Data
- Romania
- Business
website: https://firmoscop.ro/
---
