---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: USAREF Agentic Access
  operation_count: 44
  slug: usaref-dev-agentic-access
  summary_line: 44 operations · 21 acting
api_count: 1
apis:
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: Retention. HMAC-signed webhooks, the free /v1/changes feed (past moves and freshness), and the free /v1/calendar feed (derived reverify window; next_effective_known only from current.effective_to; not
  name: USAREF Alerts API
  slug: usaref-dev-alerts-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: Computed answers over the reference data - VAT breakdowns, wage checks, working days, income tax, statutory interest (Actual/365 simple on the cited statutory-interest series), employment cost (CA, MX
  name: USAREF Answers API
  slug: usaref-dev-answers-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: 'Series certified extracts: one value together with its citation, the fingerprint of the archived source document, and how it was verified, at GET /v1/certified/{country}/{series}. Answer receipts (kin'
  name: USAREF Certified API
  slug: usaref-dev-certified-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: Machine-readable descriptions of what is served and what it costs.
  name: USAREF Discovery API
  slug: usaref-dev-discovery-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: No payment and no key. Public holidays for every country, the catalog, the change/freshness feed, the re-verification calendar (GET /v1/calendar), the business-day tools (GET /v1/business-days/*), and
  name: USAREF Free API
  slug: usaref-dev-free-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: The Jobs API from USAREF — 9 operation(s) for jobs.
  name: USAREF Jobs API
  slug: usaref-dev-jobs-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: The Keys API from USAREF — 4 operation(s) for keys.
  name: USAREF Keys API
  slug: usaref-dev-keys-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: Current and historical values of a government reference series, each cited to the official instrument that set it.
  name: USAREF Reference data API
  slug: usaref-dev-reference-data-api
- baseURL: https://usaref.dev
  baseurl_source: declared
  description: Endpoints aimed at other x402 sellers, notably cross-border VAT determination for digital sales.
  name: USAREF x402 sellers API
  slug: usaref-dev-x402-sellers-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/usaref-dev/capabilities/usaref-dev-capability-edges.yml
  title: USAREF Business Capability Map
  type: CapabilityMap
  url: capabilities/usaref-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usaref-dev/agentic-access/usaref-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usaref-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usaref-dev/plans/usaref-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usaref-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usaref-dev/rules/usaref-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/usaref-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/usaref-dev/json-ld/usaref-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usaref-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/usaref-dev/vocabulary/usaref-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usaref-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usaref-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usaref-dev/data-model/usaref-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usaref-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/usaref-dev/errors/usaref-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usaref-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usaref-dev/conformance/usaref-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usaref-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usaref-dev/llms/usaref-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usaref-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/usaref-dev/a2a/usaref-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usaref-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/usaref-dev/well-known/usaref-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usaref-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/usaref-dev/well-known/usaref-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usaref-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/usaref-dev/hosts/usaref-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usaref-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/usaref-dev/vendors/usaref-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usaref-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://usaref.dev/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/usaref-dev/authentication/usaref-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usaref-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usaref-dev/security/usaref-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usaref-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usaref-dev/security/usaref-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usaref-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usaref.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://usaref.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://usaref.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://usaref.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://usaref.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usaref.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usaref.dev/privacy
created: '2026-11-27'
description: USAREF provides North American government reference data, offering every value cited to its official source with effective and last‑verified dates. The service delivers free public‑holiday calendars, country catalogs, change logs, and re‑verification windows via a simple JSON API. While no API key is required for basic endpoints, paid plans enable higher‑volume access and additional features. USAREF aims to ensure data accuracy and transparency for developers and analysts accessing governmental datasets.
image: https://usaref.dev/og.png
json_schemas:
- name: AnswerReceipt
  property_count: 9
  slug: usaref-dev-answer-receipt
- name: CertifiedExtract
  property_count: 5
  slug: usaref-dev-certified-extract
- name: SeriesValue
  property_count: 15
  slug: usaref-dev-series-value
- name: SettlementDateAnswer
  property_count: 11
  slug: usaref-dev-settlement-date-answer
- name: StatutoryInterestAnswer
  property_count: 15
  slug: usaref-dev-statutory-interest-answer
jsonld:
- class_count: 7
  name: Usaref Dev Context
  property_count: 54
  slug: usaref-dev-context
layout: provider
modified: '2026-11-27'
name: USAREF
nav: Providers
network: true
overview: 'USAREF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Alerts API, Answers API, Certified API, and 6 more. Tagged areas include Government, Reference Data, and North America.


  The USAREF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  USAREF''s developer surface includes authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: USAREF Plans Pricing
  plan_count: 10
  slug: usaref-dev-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: USAREF API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 5
  slug: usaref-dev-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 13.3
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: USAREF Authentication
  slug: usaref-dev-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: USAREF Domain Security
  slug: usaref-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: USAREF Vulnerability Disclosure
  slug: usaref-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: usaref-dev-obtain-free-key
  slug: usaref-dev-obtain-free-key
  url: https://artifacts.apis.io/usaref-dev/skills/usaref-dev-obtain-free-key.md
slug: usaref-dev
tags:
- Government
- Reference Data
- North America
website: https://usaref.dev/
---
