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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GROO reality Agentic Access
  operation_count: 8
  slug: groo-cz-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Aktuality API from GROO reality — 1 operation(s) for aktuality.
  name: GROO reality Aktuality API
  slug: groo-cz-aktuality-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Ciselniky API from GROO reality — 1 operation(s) for ciselniky.
  name: GROO reality Ciselniky API
  slug: groo-cz-ciselniky-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Kontakt API from GROO reality — 1 operation(s) for kontakt.
  name: GROO reality Kontakt API
  slug: groo-cz-kontakt-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Nabidky API from GROO reality — 2 operation(s) for nabidky.
  name: GROO reality Nabidky API
  slug: groo-cz-nabidky-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Poptavky API from GROO reality — 1 operation(s) for poptavky.
  name: GROO reality Poptavky API
  slug: groo-cz-poptavky-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Projekty API from GROO reality — 1 operation(s) for projekty.
  name: GROO reality Projekty API
  slug: groo-cz-projekty-api
- baseURL: https://www.groo.cz/api/v1
  baseurl_source: declared
  description: The Reference API from GROO reality — 1 operation(s) for reference.
  name: GROO reality Reference API
  slug: groo-cz-reference-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/groo-cz/agentic-access/groo-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/groo-cz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/groo-cz/rules/groo-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/groo-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/groo-cz/errors/groo-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/groo-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/groo-cz/conformance/groo-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groo-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groo-cz/llms/groo-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groo-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/groo-cz/mcp/groo-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/groo-cz-mcp.yml
- group: other
  href: https://artifacts.apis.io/groo-cz/hosts/groo-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groo-cz-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.groo.cz/reference
- group: auth
  href: https://artifacts.apis.io/groo-cz/security/groo-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groo-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.groo.cz/
created: '2026-11-10'
description: GROO reality is a Czech real estate brokerage founded in 2000, operating in Prague and surrounding areas. The company offers personal broker services, focusing on client care and market expertise. The website provides property listings, company information, contact details, and access to a public API for property data. It includes an llms.txt overview for AI agents and an OpenAPI description at /openapi.json.
image: https://www.groo.cz/photos/2026-07-04/8661030fa2ace68dbaa6b102a77a3fff.hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.groo.cz.
  name: GROO reality MCP Server
  slug: groo-cz-mcp-yml
modified: '2026-11-10'
name: GROO reality
nav: Providers
network: true
overview: 'GROO reality publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Aktuality API, Ciselniky API, Kontakt API, and 4 more. Tagged areas include Real Estate, Brokerage, Prague, and Property Listings.


  The GROO reality catalog on APIs.io includes 1 Spectral governance ruleset.


  GROO reality''s developer surface includes API reference and 9 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: GROO reality API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: groo-cz-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 20.6
      score: 7.5
      weight: 0.15
    base: 22.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.9
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/groo-cz/groo-cz-2026-12-08T213352.png
security:
- kind: domain-security
  name: GROO reality Domain Security
  slug: groo-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: groo-cz
tags:
- Real Estate
- Brokerage
- Prague
- Property Listings
website: https://www.groo.cz/
---
