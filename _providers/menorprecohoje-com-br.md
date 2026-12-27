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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Menor Preço Hoje Agentic Access
  operation_count: 10
  slug: menorprecohoje-com-br-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://www.menorprecohoje.com.br/agent/v1
  baseurl_source: declared
  description: The Discovery API from Menor Preço Hoje — 3 operation(s) for discovery.
  name: Menor Preço Hoje Discovery API
  slug: menorprecohoje-com-br-discovery-api
- baseURL: https://www.menorprecohoje.com.br/agent/v1
  baseurl_source: declared
  description: The Markets API from Menor Preço Hoje — 1 operation(s) for markets.
  name: Menor Preço Hoje Markets API
  slug: menorprecohoje-com-br-markets-api
- baseURL: https://www.menorprecohoje.com.br/agent/v1
  baseurl_source: declared
  description: The Offers API from Menor Preço Hoje — 4 operation(s) for offers.
  name: Menor Preço Hoje Offers API
  slug: menorprecohoje-com-br-offers-api
- baseURL: https://www.menorprecohoje.com.br/agent/v1
  baseurl_source: declared
  description: The Temporal API from Menor Preço Hoje — 2 operation(s) for temporal.
  name: Menor Preço Hoje Temporal API
  slug: menorprecohoje-com-br-temporal-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/menorprecohoje-com-br/agentic-access/menorprecohoje-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/menorprecohoje-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/rules/menorprecohoje-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/menorprecohoje-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/json-ld/menorprecohoje-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/menorprecohoje-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/vocabulary/menorprecohoje-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/menorprecohoje-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/data-model/menorprecohoje-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/menorprecohoje-com-br-data-model.yml
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/errors/menorprecohoje-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/menorprecohoje-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/menorprecohoje-com-br/conformance/menorprecohoje-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/menorprecohoje-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/menorprecohoje-com-br/llms/menorprecohoje-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/menorprecohoje-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/menorprecohoje-com-br/well-known/menorprecohoje-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/menorprecohoje-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/menorprecohoje-com-br/hosts/menorprecohoje-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/menorprecohoje-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/menorprecohoje-com-br/vendors/menorprecohoje-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/menorprecohoje-com-br-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.menorprecohoje.com.br/developers
- group: auth
  href: https://artifacts.apis.io/menorprecohoje-com-br/security/menorprecohoje-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menorprecohoje-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://menorprecohoje.com.br/
created: '2026-11-18'
description: Menor Preço Hoje is a Brazilian platform that provides local price intelligence, allowing users to search for products, compare offers across markets in Lages, and make better purchasing decisions. It offers API access, MCP integration, and detailed pricing data for consumers and businesses, with plans for various user segments including premium, commerce, and supplier solutions.
image: https://www.menorprecohoje.com.br/mph-social-card-smile-v4-1200x630.jpg
json_schemas:
- name: BestPriceResponse
  property_count: 8
  slug: menorprecohoje-com-br-best-price-response
jsonld:
- class_count: 3
  name: Menorprecohoje Com Br Context
  property_count: 32
  slug: menorprecohoje-com-br-context
layout: provider
modified: '2026-11-18'
name: Menor Preço Hoje
nav: Providers
network: true
overview: 'Menor Preço Hoje publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Markets API, Offers API, and 1 more. Tagged areas include Price Comparison, Brazilian, Retail Tech, and Consumer Platform.


  The Menor Preço Hoje catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Menor Preço Hoje''s developer surface includes API reference and 13 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Menor Preço Hoje API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: menorprecohoje-com-br-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/menorprecohoje-com-br/menorprecohoje-com-br-2026-12-08T230735.png
security:
- kind: domain-security
  name: Menor Preço Hoje Domain Security
  slug: menorprecohoje-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: menorprecohoje-com-br
tags:
- Price Comparison
- Brazilian
- Retail Tech
- Consumer Platform
website: https://menorprecohoje.com.br/
---
