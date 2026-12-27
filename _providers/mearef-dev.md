---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Mearef Agentic Access
  operation_count: 44
  slug: mearef-dev-agentic-access
  summary_line: 44 operations · 21 acting
api_count: 1
apis:
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: Retention. HMAC-signed webhooks, the free /v1/changes feed (past moves and freshness), and the free /v1/calendar feed (derived reverify window; next_effective_known only from current.effective_to; not
  name: Mearef Alerts API
  slug: mearef-dev-alerts-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: Computed answers over the reference data - VAT breakdowns, wage checks, working days, income tax, statutory interest (Actual/365 simple on the cited statutory-interest series), employment cost (AE onl
  name: Mearef Answers API
  slug: mearef-dev-answers-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: 'Series certified extracts: one value together with its citation, the fingerprint of the archived source document, and how it was verified, at GET /v1/certified/{country}/{series}. Answer receipts (kin'
  name: Mearef Certified API
  slug: mearef-dev-certified-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: Machine-readable descriptions of what is served and what it costs.
  name: Mearef Discovery API
  slug: mearef-dev-discovery-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: No payment and no key. Public holidays for every country, the catalog, the change/freshness feed, the re-verification calendar (GET /v1/calendar), the business-day tools (GET /v1/business-days/*), and
  name: Mearef Free API
  slug: mearef-dev-free-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: The Jobs API from Mearef — 9 operation(s) for jobs.
  name: Mearef Jobs API
  slug: mearef-dev-jobs-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: The Keys API from Mearef — 4 operation(s) for keys.
  name: Mearef Keys API
  slug: mearef-dev-keys-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: Current and historical values of a government reference series, each cited to the official instrument that set it.
  name: Mearef Reference data API
  slug: mearef-dev-reference-data-api
- baseURL: https://mearef.dev
  baseurl_source: declared
  description: Endpoints aimed at other x402 sellers, notably cross-border VAT determination for digital sales.
  name: Mearef x402 sellers API
  slug: mearef-dev-x402-sellers-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/mearef-dev/capabilities/mearef-dev-capability-edges.yml
  title: Mearef Business Capability Map
  type: CapabilityMap
  url: capabilities/mearef-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mearef-dev/agentic-access/mearef-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mearef-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mearef-dev/plans/mearef-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mearef-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mearef-dev/rules/mearef-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mearef-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mearef-dev/json-ld/mearef-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mearef-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mearef-dev/vocabulary/mearef-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mearef-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mearef-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mearef-dev/data-model/mearef-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mearef-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/mearef-dev/errors/mearef-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mearef-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mearef-dev/conformance/mearef-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mearef-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mearef-dev/llms/mearef-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mearef-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/mearef-dev/a2a/mearef-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mearef-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mearef-dev/mcp/mearef-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mearef-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mearef-dev/well-known/mearef-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mearef-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/mearef-dev/well-known/mearef-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mearef-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mearef-dev/hosts/mearef-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mearef-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mearef-dev/vendors/mearef-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mearef-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://mearef.dev/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/mearef-dev/authentication/mearef-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mearef-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mearef-dev/security/mearef-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mearef-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mearef-dev/security/mearef-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mearef-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mearef.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://mearef.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mearef.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://mearef.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mearef.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mearef.dev/privacy
created: '2026-11-18'
description: Mearef provides Middle Eastern government reference data, offering every value cited to its official source, complete with effective dates and last-verified timestamps. The platform serves a public API delivering structured data on countries, regions, and governmental entities, supporting both free and paid usage tiers. Documentation, pricing, and status information are openly available, and the service emphasizes data accuracy and transparency.
image: https://mearef.dev/og.png
json_schemas:
- name: AnswerReceipt
  property_count: 9
  slug: mearef-dev-answer-receipt
- name: CertifiedExtract
  property_count: 5
  slug: mearef-dev-certified-extract
- name: SeriesValue
  property_count: 15
  slug: mearef-dev-series-value
- name: SettlementDateAnswer
  property_count: 11
  slug: mearef-dev-settlement-date-answer
- name: StatutoryInterestAnswer
  property_count: 15
  slug: mearef-dev-statutory-interest-answer
jsonld:
- class_count: 7
  name: Mearef Dev Context
  property_count: 54
  slug: mearef-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mearef.dev.
  name: Mearef MCP Server
  slug: mearef-dev-mcp-yml
modified: '2026-11-18'
name: Mearef
nav: Providers
network: true
overview: 'Mearef publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Alerts API, Answers API, Certified API, and 6 more. Tagged areas include Company, Data, Government, and Middle East.


  The Mearef catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mearef''s developer surface includes authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: Mearef Plans Pricing
  plan_count: 10
  slug: mearef-dev-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Mearef API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 5
  slug: mearef-dev-rules
score:
  band: developing
  composite: 48.6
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
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 22.7
    discoverability: 76.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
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
screenshot: https://apis.io/screenshots/mearef-dev/mearef-dev-2026-12-08T230522.png
security:
- kind: authentication
  name: Mearef Authentication
  slug: mearef-dev-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Mearef Domain Security
  slug: mearef-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mearef Vulnerability Disclosure
  slug: mearef-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: mearef-dev-obtain-free-key
  slug: mearef-dev-obtain-free-key
  url: https://artifacts.apis.io/mearef-dev/skills/mearef-dev-obtain-free-key.md
slug: mearef-dev
tags:
- Company
- Data
- Government
- Middle East
website: https://mearef.dev/
---
