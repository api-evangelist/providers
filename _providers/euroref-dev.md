---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://euroref.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Retention. HMAC-signed webhooks, the free /v1/changes feed (past moves and freshness), and the free /v1/calendar feed (derived reverify window; next_effective_known only from current.effective_to; not
  name: Euroref Alerts API
  slug: euroref-dev-alerts-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  description: Computed answers over the reference data - VAT breakdowns, wage checks, working days, income tax, statutory interest (Actual/365 simple on the cited statutory-interest series), employment cost (DE, ES
  name: Euroref Answers API
  slug: euroref-dev-answers-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  description: 'Series certified extracts: one value together with its citation, the fingerprint of the archived source document, and how it was verified, at GET /v1/certified/{country}/{series}. Answer receipts (kin'
  name: Euroref Certified API
  slug: euroref-dev-certified-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-readable descriptions of what is served and what it costs.
  name: Euroref Discovery API
  slug: euroref-dev-discovery-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  conformant_ops: 0
  description: No payment and no key. Public holidays for every country, the catalog, the change/freshness feed, the re-verification calendar (GET /v1/calendar), the business-day tools (GET /v1/business-days/*), and
  name: Euroref Free API
  slug: euroref-dev-free-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  description: The Jobs API from Euroref — 9 operation(s) for jobs.
  name: Euroref Jobs API
  slug: euroref-dev-jobs-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  description: The Keys API from Euroref — 4 operation(s) for keys.
  name: Euroref Keys API
  slug: euroref-dev-keys-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  conformant_ops: 0
  description: Current and historical values of a government reference series, each cited to the official instrument that set it.
  name: Euroref Reference data API
  slug: euroref-dev-reference-data-api
- baseURL: https://euroref.dev
  baseurl_source: declared
  description: Endpoints aimed at other x402 sellers, notably cross-border VAT determination for digital sales.
  name: Euroref x402 sellers API
  slug: euroref-dev-x402-sellers-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/euroref-dev/capabilities/euroref-dev-capability-edges.yml
  title: Euroref Business Capability Map
  type: CapabilityMap
  url: capabilities/euroref-dev-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/euroref-dev/rate-limits/euroref-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/euroref-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/euroref-dev/plans/euroref-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/euroref-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/euroref-dev/data-model/euroref-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/euroref-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/euroref-dev/authentication/euroref-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/euroref-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://euroref.dev/status
- group: design
  href: https://artifacts.apis.io/euroref-dev/lifecycle/euroref-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/euroref-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/euroref-dev/errors/euroref-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/euroref-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/euroref-dev/llms/euroref-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/euroref-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/euroref-dev/a2a/euroref-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/euroref-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/euroref-dev/mcp/euroref-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/euroref-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/euroref-dev/mcp/euroref-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/euroref-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/euroref-dev/well-known/euroref-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/euroref-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/euroref-dev/well-known/euroref-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/euroref-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/euroref-dev/hosts/euroref-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euroref-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/euroref-dev/vendors/euroref-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euroref-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://euroref.dev/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/euroref-dev/security/euroref-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/euroref-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/euroref-dev/security/euroref-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euroref-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://euroref.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://euroref.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://euroref.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://euroref.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://euroref.dev/status
- group: commercial
  title: ''
  type: Pricing
  url: https://euroref.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://euroref.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://euroref.dev/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://euroref.dev/docs
- group: commercial
  href: https://artifacts.apis.io/euroref-dev/terms/euroref-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/euroref-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/euroref-dev/privacy/euroref-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/euroref-dev-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/euroref-dev/ai-preferences/euroref-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/euroref-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/euroref-dev/data-license/euroref-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/euroref-dev-data-license.yml
created: '2026-11-07'
description: Euroref provides European government reference data, each value cited to its official source with effective and last‑verified dates. It tracks accuracy, documenting cases where published government reference values are wrong and tracing each error to the governing instrument.
image: https://euroref.dev/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at euroref.dev.
  name: Euroref MCP Server
  slug: euroref-dev-mcp-yml
modified: '2026-11-07'
name: Euroref
nav: Providers
network: true
overview: 'Euroref publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Alerts API, Answers API, Certified API, and 6 more. Tagged areas include Reference Data, Government, Europe, and Open Data.


  Euroref''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 26 more developer resources.'
plans:
- name: Euroref Plans Pricing
  plan_count: 4
  slug: euroref-dev-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Euroref Rate Limits
  slug: euroref-dev-rate-limits
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.45
      facet: regulatory
      mean: 13.3
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.75
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 57.2
    developer_ergonomics: 53.5
    discoverability: 76.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 52.7
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Euroref Authentication
  slug: euroref-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Euroref Domain Security
  slug: euroref-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Euroref Vulnerability Disclosure
  slug: euroref-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: euroref-dev
tags:
- Reference Data
- Government
- Europe
- Open Data
website: https://euroref.dev/
---
