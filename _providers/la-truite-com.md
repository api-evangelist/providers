---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: La Truite d'Argent Agentic Access
  operation_count: 6
  slug: la-truite-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.la-truite.com/api/v1
  baseurl_source: declared
  description: Live beschikbaarheid, prijzen en restricties per periode. Begin een boekingsflow hier.
  name: La Truite d'Argent Beschikbaarheid API
  slug: la-truite-com-beschikbaarheid-api
- baseURL: https://www.la-truite.com/api/v1
  baseurl_source: declared
  description: Prijsofferte + directe boekingslink (deeplink naar la-truite.com met UTM-tags). Read-only — boeking voltooit de gast zelf op de site.
  name: La Truite d'Argent Boeken API
  slug: la-truite-com-boeken-api
- baseURL: https://www.la-truite.com/api/v1
  baseurl_source: declared
  description: Statische resort- en accommodatie-informatie (locatie, concept, types, kenmerken).
  name: La Truite d'Argent Informatie API
  slug: la-truite-com-informatie-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/la-truite-com/capabilities/la-truite-com-capability-edges.yml
  title: La Truite d'Argent Business Capability Map
  type: CapabilityMap
  url: capabilities/la-truite-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/la-truite-com/agentic-access/la-truite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/la-truite-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/la-truite-com/rules/la-truite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/la-truite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/la-truite-com/json-ld/la-truite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/la-truite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/la-truite-com/vocabulary/la-truite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/la-truite-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/la-truite-com/data-model/la-truite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/la-truite-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/la-truite-com/errors/la-truite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/la-truite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/la-truite-com/conformance/la-truite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-truite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/la-truite-com/llms/la-truite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-truite-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/la-truite-com/mcp/la-truite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/la-truite-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/la-truite-com/hosts/la-truite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/la-truite-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.la-truite.com/en/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.la-truite.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/la-truite-com/authentication/la-truite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/la-truite-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/la-truite-com/security/la-truite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-truite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.la-truite.com/
created: '2026-11-14'
description: La Truite d'Argent is a boutique hospitality business offering romantic weekend stays in the Ardennes. Founded in 1998, the company provides a range of accommodations including lodges, chalets, cabins, and luxury suites, all designed for adults-only retreats. Their services include curated dining experiences, wellness suites, and outdoor activities such as hiking and mountain biking. The brand emphasizes personalized service, sustainability, and a serene natural setting, catering to couples and small groups seeking a peaceful getaway.
image: https://www.la-truite.com/assets/images/hero/la-truite-dargent-vooraanzicht-1600.jpg
json_schemas:
- name: BeschikbaarheidResponse
  property_count: 3
  slug: la-truite-com-beschikbaarheid-response
- name: CamperResponse
  property_count: 3
  slug: la-truite-com-camper-response
- name: InfoResponse
  property_count: 3
  slug: la-truite-com-info-response
- name: QuoteRequest
  property_count: 5
  slug: la-truite-com-quote-request
- name: QuoteResponse
  property_count: 3
  slug: la-truite-com-quote-response
- name: RestaurantResponse
  property_count: 3
  slug: la-truite-com-restaurant-response
jsonld:
- class_count: 14
  name: La Truite Com Context
  property_count: 36
  slug: la-truite-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.la-truite.com.
  name: La Truite d'Argent MCP Server
  slug: la-truite-com-mcp-yml
modified: '2026-11-14'
name: La Truite d'Argent
nav: Providers
network: true
overview: 'La Truite d''Argent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Beschikbaarheid API, Boeken API, and Informatie API. Tagged areas include Hospitality, Travel, Boutique, Romantic Getaway, and Ardennes.


  The La Truite d''Argent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  La Truite d''Argent''s developer surface includes authentication and 15 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: La Truite d'Argent API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: la-truite-com-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/la-truite-com/la-truite-com-2026-12-08T223750.png
security:
- kind: authentication
  name: La Truite d'Argent Authentication
  slug: la-truite-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: La Truite d'Argent Domain Security
  slug: la-truite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: la-truite-com
tags:
- Hospitality
- Travel
- Boutique
- Romantic Getaway
- Ardennes
website: https://www.la-truite.com/
---
