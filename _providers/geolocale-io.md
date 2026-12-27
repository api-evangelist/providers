---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GeoLocale Agentic Access
  operation_count: 3
  slug: geolocale-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: A remote Model Context Protocol server over Streamable HTTP, free with no account or key, offering read-only tools to find covered cities, compare a city's neighborhoods, read everything counted aroun
  name: GeoLocale MCP Connector
  slug: geolocale-mcp-connector
- baseURL: https://geolocale.io/api/v1
  baseurl_source: declared
  description: The Cities API from GeoLocale, for cities.
  name: GeoLocale Cities API
  slug: geolocale-io-cities-api
- baseURL: https://geolocale.io/api/v1
  baseurl_source: declared
  description: The Compare API from GeoLocale, for compare.
  name: GeoLocale Compare API
  slug: geolocale-io-compare-api
- baseURL: https://geolocale.io/api/v1
  baseurl_source: declared
  description: The Neighborhood API from GeoLocale, for neighborhood.
  name: GeoLocale Neighborhood API
  slug: geolocale-io-neighborhood-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/geolocale-io/agentic-access/geolocale-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geolocale-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/geolocale-io/rate-limits/geolocale-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geolocale-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geolocale-io/plans/geolocale-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geolocale-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/rules/geolocale-io-rules.yml
  title: ''
  type: Spectral
  url: rules/geolocale-io-rules.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/json-ld/geolocale-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geolocale-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/geolocale-io/vocabulary/geolocale-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geolocale-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geolocale-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/data-model/geolocale-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geolocale-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/components/geolocale-io-components.yml
  title: ''
  type: Components
  url: components/geolocale-io-components.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/conventions/geolocale-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/geolocale-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/lifecycle/geolocale-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/geolocale-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/errors/geolocale-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geolocale-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geolocale-io/conformance/geolocale-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geolocale-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geolocale-io/llms/geolocale-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geolocale-io-llms.txt
- group: build
  href: https://artifacts.apis.io/geolocale-io/mcp/geolocale-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/geolocale-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/geolocale-io/mcp/geolocale-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geolocale-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/geolocale-io/hosts/geolocale-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/geolocale-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/geolocale-io/integrations/geolocale-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/geolocale-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/geolocale-io/vendors/geolocale-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/geolocale-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/geolocale-io/authentication/geolocale-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geolocale-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geolocale-io/security/geolocale-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geolocale-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geolocale.io/
- group: docs
  title: ''
  type: Documentation
  url: https://geolocale.io/enterprise
- group: start
  title: ''
  type: GettingStarted
  url: https://geolocale.io/en/connector
- group: operate
  title: ''
  type: Support
  url: https://geolocale.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geolocale.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geolocale.io/privacy
- group: company
  title: ''
  type: About
  url: https://geolocale.io/en/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://geolocale.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://geolocale.io/enterprise
created: '2026-12-25'
description: GeoLocale is a map of neighborhoods, on the web at geolocale.io and as a free iPhone and iPad app, that shows what is around each neighborhood -- how many everyday places (rail and metro stations, supermarkets, pharmacies, clinics, hospitals, parks, gyms, schools, restaurants, cafes) lie within 1 km of its centre and which one is nearest, counted from OpenStreetMap and dated. It exposes the same counts to software through a free, keyless, read-only Model Context Protocol connector and a JSON REST interface described in OpenAPI 3.1, plus an embeddable neighborhood card for listing pages.
image: https://geolocale.io/favicon.png
json_schemas:
- name: Cities
  property_count: 4
  slug: geolocale-io-cities
- name: Compare
  property_count: 12
  slug: geolocale-io-compare
- name: Neighborhood
  property_count: 12
  slug: geolocale-io-neighborhood
jsonld:
- class_count: 6
  name: Geolocale Io Context
  property_count: 24
  slug: geolocale-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at geolocale.io over streamable HTTP; 4 tools listed.
  name: GeoLocale MCP connector
  slug: geolocale-mcp-connector
modified: '2026-12-25'
name: GeoLocale
nav: Providers
network: true
overview: 'GeoLocale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cities API, Compare API, Neighborhood API, and 1 more. Tagged areas include Company, Neighborhoods, Geospatial, OpenStreetMap, and Real Estate.


  The GeoLocale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeoLocale''s developer surface includes authentication, documentation, getting-started guide, support, pricing, and 25 more developer resources.'
plans:
- name: GeoLocale Plans Pricing
  plan_count: 2
  slug: geolocale-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: GeoLocale Rate Limits
  slug: geolocale-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GeoLocale API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: geolocale-io-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 47.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GeoLocale Authentication
  slug: geolocale-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: GeoLocale Domain Security
  slug: geolocale-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: neighborhood-research
  slug: geolocale-io-neighborhood-research
  url: https://artifacts.apis.io/geolocale-io/skills/geolocale-io-neighborhood-research.md
slug: geolocale-io
tags:
- Company
- Neighborhoods
- Geospatial
- OpenStreetMap
- Real Estate
- Relocation
- Points of Interest
- MCP
website: https://geolocale.io/
---
