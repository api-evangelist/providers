---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Serbia Company Data Agentic Access
  operation_count: 3
  slug: serbia-company-data-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://serbia-company-x402.vercel.app
  baseurl_source: spec
  description: The Company API from Serbia Company Data — 2 operation(s) for company.
  name: Serbia Company Data Company API
  slug: serbia-company-data-company-api
- baseURL: https://serbia-company-x402.vercel.app
  baseurl_source: spec
  description: The Search API from Serbia Company Data — 1 operation(s) for search.
  name: Serbia Company Data Search API
  slug: serbia-company-data-search-api
artifact_total: 18
collections:
- collection_type: open
  name: Serbia Data Company API
  slug: open-serbia-company-data-company-api
- collection_type: open
  name: Serbia Company Data Search API
  slug: open-serbia-company-data-search-api
common:
- group: company
  title: ''
  type: Website
  url: https://serbia-company-x402.vercel.app/
- group: auth
  href: https://artifacts.apis.io/serbia-company-data/security/serbia-company-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serbia-company-data-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/serbia-company-data/agentic-access/serbia-company-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serbia-company-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/serbia-company-data/authentication/serbia-company-data-authentication.yml
  title: x402 payment-gated access profile (no accounts, no API keys)
  type: Authentication
  url: authentication/serbia-company-data-authentication.yml
- group: design
  href: https://artifacts.apis.io/serbia-company-data/conventions/serbia-company-data-conventions.yml
  title: Cross-cutting request/response semantics
  type: Conventions
  url: conventions/serbia-company-data-conventions.yml
- group: design
  href: https://artifacts.apis.io/serbia-company-data/errors/serbia-company-data-problem-types.yml
  title: Error catalog (402 payment challenge + observed failure modes)
  type: ErrorCatalog
  url: errors/serbia-company-data-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serbia-company-data/lifecycle/serbia-company-data-lifecycle.yml
  title: Versioning, dataset currency, and upstream APR provenance
  type: Lifecycle
  url: lifecycle/serbia-company-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/serbia-company-data/conformance/serbia-company-data-conformance.yml
  title: Standards conformance (OpenAPI 3.1, APIs.json 0.21, x402 v2, JSON Schema 2020-12)
  type: Conformance
  url: conformance/serbia-company-data-conformance.yml
- group: design
  href: https://artifacts.apis.io/serbia-company-data/data-model/serbia-company-data-data-model.yml
  title: Company / FinancialStatement / Municipality entity graph
  type: DataModel
  url: data-model/serbia-company-data-data-model.yml
- group: start
  href: https://artifacts.apis.io/serbia-company-data/sandbox/serbia-company-data-sandbox.yml
  title: Free /api/sample route, published example identifiers, and the 402 dry run
  type: Sandbox
  url: sandbox/serbia-company-data-sandbox.yml
- group: build
  href: https://artifacts.apis.io/serbia-company-data/examples/serbia-company-data-sample-response.json
  title: Free sample company profile response (captured verbatim)
  type: Examples
  url: examples/serbia-company-data-sample-response.json
- group: build
  href: https://artifacts.apis.io/serbia-company-data/examples/serbia-company-data-402-payment-required.json
  title: Decoded x402 PAYMENT-REQUIRED challenges for all three priced operations
  type: Examples
  url: examples/serbia-company-data-402-payment-required.json
- group: docs
  href: https://artifacts.apis.io/serbia-company-data/json-schema/serbia-company-data-getSerbianCompany-bazaar-schema.json
  title: JSON Schema 2020-12 documents published in the x402 bazaar extension
  type: JSONSchema
  url: json-schema/serbia-company-data-getSerbianCompany-bazaar-schema.json
- group: agent
  href: https://artifacts.apis.io/serbia-company-data/well-known/serbia-company-data-well-known.yml
  title: /.well-known probe index (apis.json 200; everything else 404)
  type: WellKnown
  url: well-known/serbia-company-data-well-known.yml
- group: agent
  href: https://artifacts.apis.io/serbia-company-data/llms/serbia-company-data-llms.txt
  title: Generated llms.txt (the provider publishes none)
  type: LLMsTxt
  url: llms/serbia-company-data-llms.txt
- group: other
  href: https://artifacts.apis.io/serbia-company-data/overlays/serbia-company-data-openapi-overlay.yaml
  title: API Evangelist overlay — tags, descriptions, and the two undeclared free routes
  type: Overlay
  url: overlays/serbia-company-data-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/serbia-company-data/mcp/serbia-company-data-mcp.yml
  title: Candidate MCP tool list derived from the OpenAPI — no server is published
  type: X-MCPServerCandidate
  url: mcp/serbia-company-data-mcp.yml
- group: agent
  href: https://artifacts.apis.io/serbia-company-data/skills/_index.yml
  title: Packaged agent skills grounded in the published operationIds
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/serbia-company-data/plans/serbia-company-data-plans-pricing.yml
  title: Pay-per-call pricing — no tiers; price published per route and carried in the 402 challenge
  type: Plans
  url: plans/serbia-company-data-plans-pricing.yml
- group: commercial
  title: Published per-route USDC pricing on the landing page
  type: Pricing
  url: https://serbia-company-x402.vercel.app/
- group: operate
  href: https://artifacts.apis.io/serbia-company-data/rate-limits/serbia-company-data-rate-limits.yml
  title: Rate-limit probe — none published, no RateLimit headers observed
  type: RateLimits
  url: rate-limits/serbia-company-data-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/serbia-company-data/examples/serbia-company-data-health-response.json
  title: Health + dataset provenance metadata response (captured verbatim)
  type: Examples
  url: examples/serbia-company-data-health-response.json
created: '2026-07-28'
description: A single-purpose, pay-per-call REST API serving normalized Serbian company registry data and latest financial-statement summaries from official APR high-value open data. Access is gated by HTTP 402 micropayments via the x402 protocol settled in Base USDC, requiring no account or API key.
examples:
- key_count: 2
  name: Serbia Company Data 402 Payment Required
  slug: serbia-company-data-402-payment-required
- key_count: 5
  name: Serbia Company Data Health Response
  slug: serbia-company-data-health-response
- key_count: 3
  name: Serbia Company Data Sample Response
  slug: serbia-company-data-sample-response
image: https://serbia-company-x402.vercel.app/favicon.svg
json_schemas:
- name: Serbia Company Data Batchgetserbiancompanies Bazaar
  property_count: 2
  slug: serbia-company-data-batchGetSerbianCompanies-bazaar
- name: Serbia Company Data Getserbiancompany Bazaar
  property_count: 2
  slug: serbia-company-data-getSerbianCompany-bazaar
- name: Serbia Company Data Searchserbiancompanies Bazaar
  property_count: 2
  slug: serbia-company-data-searchSerbianCompanies-bazaar
layout: provider
modified: '2026-08-14'
name: Serbia Company Data
nav: Providers
network: true
overview: 'Serbia Company Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Company API and Search API. Tagged areas include Serbia, Company Data, Business Registry, Open Data, and x402.


  The Serbia Company Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Serbia Company Data''s developer surface includes authentication, sandbox, code examples, pricing, and 18 more developer resources.'
plans:
- name: Serbia Company Data Plans Pricing
  plan_count: 0
  slug: serbia-company-data-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Serbia Company Data Rate Limits
  slug: serbia-company-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Serbia Company Data API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: serbia-company-data-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 13.3
      score: 14.6
      weight: 0.15
    base: 32.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.16
  coverage:
    artifact_dirs: 27
    catalog_earned: 33.5
    catalog_earned_first_party: 0.0
    catalog_gap: 81.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 40.1
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - serbia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/serbia-company-data/serbia-company-data-2026-09-02T154940.png
security:
- kind: authentication
  name: Serbia Company Data Authentication
  slug: serbia-company-data-authentication
  summary_line: none/x402-payment · 1 scheme
- kind: domain-security
  name: Serbia Company Data Domain Security
  slug: serbia-company-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Look up a Serbian company by registration number
  slug: serbia-company-data-lookup-serbian-company
  url: https://artifacts.apis.io/serbia-company-data/skills/serbia-company-data-lookup-serbian-company.md
- name: Search Serbian companies by name and resolve them in bulk
  slug: serbia-company-data-search-and-resolve
  url: https://artifacts.apis.io/serbia-company-data/skills/serbia-company-data-search-and-resolve.md
slug: serbia-company-data
tags:
- Serbia
- Company Data
- Business Registry
- Open Data
- x402
- Base Usdc
- OpenAPI
- Financial Statements
- Pay-per-call
- Agent-Native
website: https://serbia-company-x402.vercel.app/
---
