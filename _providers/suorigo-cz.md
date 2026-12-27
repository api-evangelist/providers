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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://konfigurator.suorigo.cz
  baseurl_source: declared
  description: Suorigo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Suorigo API
  slug: suorigo-cz-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/suorigo-cz/rules/suorigo-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/suorigo-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/suorigo-cz/json-ld/suorigo-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suorigo-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/suorigo-cz/vocabulary/suorigo-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suorigo-cz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suorigo-cz/data-model/suorigo-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suorigo-cz-data-model.yml
- group: design
  href: https://artifacts.apis.io/suorigo-cz/conventions/suorigo-cz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/suorigo-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/suorigo-cz/conventions/suorigo-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/suorigo-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/suorigo-cz/conformance/suorigo-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suorigo-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suorigo-cz/llms/suorigo-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suorigo-cz-llms.txt
- group: agent
  href: https://artifacts.apis.io/suorigo-cz/mcp/suorigo-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/suorigo-cz-mcp.yml
- group: other
  href: https://artifacts.apis.io/suorigo-cz/hosts/suorigo-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suorigo-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/suorigo-cz/vendors/suorigo-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suorigo-cz-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://suorigo.cz/llms.txt
- group: auth
  href: https://artifacts.apis.io/suorigo-cz/security/suorigo-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suorigo-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suorigo.cz/
created: '2026-11-26'
description: Suorigo is a Czech online custom T‑shirt printing service that allows customers to design and order printed shirts in small quantities, starting from a single piece. Operating across the Czech Republic, they handle design uploads, production in a workshop near Brno, and ship orders within 14 business days to any location in the country. The platform offers flexible pricing, with discounts for larger orders, and provides a convenient online interface for creating personalized apparel without needing a graphic designer.
image: https://suorigo.cz/opengraph-image-xg4ifa.png?opengraph-image.0zfn-ulgr958y.png
json_schemas:
- name: GetApiAresIcoResponse
  property_count: 7
  slug: suorigo-cz-get-api-ares-ico-response
- name: PostApiMcpRequest
  property_count: 4
  slug: suorigo-cz-post-api-mcp-request
- name: PostApiOrderAgentRequest
  property_count: 13
  slug: suorigo-cz-post-api-order-agent-request
- name: PostApiOrderAgentResponse
  property_count: 5
  slug: suorigo-cz-post-api-order-agent-response
- name: PostApiPriceRequest
  property_count: 5
  slug: suorigo-cz-post-api-price-request
- name: PostApiPriceResponse
  property_count: 4
  slug: suorigo-cz-post-api-price-response
jsonld:
- class_count: 8
  name: Suorigo Cz Context
  property_count: 36
  slug: suorigo-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.suorigo.cz.
  name: Suorigo MCP Server
  slug: suorigo-cz-mcp-yml
modified: '2026-11-26'
name: Suorigo
nav: Providers
network: true
overview: 'Suorigo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Custom Apparel, Print on Demand, Czech Republic, and Small‑Batch.


  The Suorigo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Suorigo''s developer surface includes API reference and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Suorigo API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: suorigo-cz-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Suorigo Domain Security
  slug: suorigo-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: suorigo-cz
tags:
- E-Commerce
- Custom Apparel
- Print on Demand
- Czech Republic
- Small‑Batch
website: https://suorigo.cz/
---
