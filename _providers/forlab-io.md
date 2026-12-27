---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ForLab Geo API Agentic Access
  operation_count: 20
  slug: forlab-io-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.forlab.io/geo/v1
  baseurl_source: declared
  description: The Analyze API from ForLab Geo API, for analyze.
  name: ForLab Geo API Analyze API
  slug: forlab-io-analyze-api
- baseURL: https://api.forlab.io/geo/v1
  baseurl_source: declared
  description: The Capabilities API from ForLab Geo API, for capabilities.
  name: ForLab Geo API Capabilities API
  slug: forlab-io-capabilities-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Contains API from ForLab Geo API, for contains.
  name: ForLab Geo API Contains API
  slug: forlab-io-contains-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Countries API from ForLab Geo API, for countries.
  name: ForLab Geo API Countries API
  slug: forlab-io-countries-api
- baseURL: https://api.forlab.io/geo/v1
  baseurl_source: declared
  description: The Format API from ForLab Geo API, for format.
  name: ForLab Geo API Format API
  slug: forlab-io-format-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Ip API from ForLab Geo API, for ip.
  name: ForLab Geo API Ip API
  slug: forlab-io-ip-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Meta API from ForLab Geo API, for meta.
  name: ForLab Geo API Meta API
  slug: forlab-io-meta-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Nearby API from ForLab Geo API, for nearby.
  name: ForLab Geo API Nearby API
  slug: forlab-io-nearby-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Phone API from ForLab Geo API, for phone.
  name: ForLab Geo API Phone API
  slug: forlab-io-phone-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Places API from ForLab Geo API, for places.
  name: ForLab Geo API Places API
  slug: forlab-io-places-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Postal API from ForLab Geo API, for postal.
  name: ForLab Geo API Postal API
  slug: forlab-io-postal-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Timezone API from ForLab Geo API, for timezone.
  name: ForLab Geo API Timezone API
  slug: forlab-io-timezone-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Health API from ForLab Geo API, for health.
  name: ForLab Geo API Health API
  slug: forlab-io-health-api
- baseURL: https://api.forlab.io/geo
  baseurl_source: declared
  description: The Openapi.json API from ForLab Geo API, for openapi.json.
  name: ForLab Geo API Openapi.json API
  slug: forlab-io-openapi-json-api
artifact_total: 32
common:
- group: build
  href: https://artifacts.apis.io/forlab-io/integrations/forlab-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/forlab-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/forlab-io/agentic-access/forlab-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/forlab-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/forlab-io/rate-limits/forlab-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/forlab-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/forlab-io/plans/forlab-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forlab-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/rules/forlab-io-rules.yml
  title: ''
  type: Spectral
  url: rules/forlab-io-rules.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/json-ld/forlab-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forlab-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/forlab-io/vocabulary/forlab-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forlab-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/forlab-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/data-model/forlab-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forlab-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/conventions/forlab-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/forlab-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/lifecycle/forlab-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forlab-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/errors/forlab-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/forlab-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/errors/forlab-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/forlab-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/forlab-io/conformance/forlab-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forlab-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/forlab-io/overlays/forlab-io-geo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/forlab-io-geo-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/forlab-io/llms/forlab-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forlab-io-llms.txt
- group: build
  href: https://artifacts.apis.io/forlab-io/mcp/forlab-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/forlab-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/forlab-io/mcp/forlab-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forlab-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/forlab-io/hosts/forlab-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/forlab-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/forlab-io/vendors/forlab-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/forlab-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.apify.com/cli/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/forlab-io/authentication/forlab-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/forlab-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/forlab-io/security/forlab-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forlab-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.forlab.io/docs/geo
- group: docs
  title: ''
  type: Documentation
  url: https://api.forlab.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.forlab.io/docs/geo
- group: agent
  title: ''
  type: LLMsTxt
  url: https://api.forlab.io/llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.forlab.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://apify.com/forlab/geo-reference/pricing
- group: other
  title: ''
  type: Marketplace
  url: https://apify.com/forlab/geo-reference
- group: start
  title: ''
  type: SignUp
  url: https://forlab.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://forlab.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forlab.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forlab.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:api@forlab.io
created: '2026-12-25'
description: The ForLab Geo API is a geographic reference API from ForLab (forlab.io), the company behind the ForLab AI video and creative studio. It looks up countries, administrative units and their GeoJSON boundaries (including Turkey's official mahalle list), point-in-polygon containment, time zones, postal codes, phone numbers, IP lookups and nearby places from one versioned dataset built on OpenStreetMap, Overture Maps and GeoNames data. Every route can be called without a key within a daily free quota; Bearer API keys are issued on request for higher volume, pay-per-use batch lookups run through an Apify Actor, and a remote MCP server exposes the routes as tools.
image: https://forlab.io/icon.png
json_schemas:
- name: AnalyzeRequest
  property_count: 3
  slug: forlab-io-analyze-request
- name: AnalyzeResponse
  property_count: 5
  slug: forlab-io-analyze-response
- name: Capabilities
  property_count: 8
  slug: forlab-io-capabilities
- name: FormatRequest
  property_count: 4
  slug: forlab-io-format-request
- name: Health
  property_count: 1
  slug: forlab-io-health
- name: ResultEnvelope
  property_count: 11
  slug: forlab-io-result-envelope
jsonld:
- class_count: 26
  name: Forlab Io Context
  property_count: 81
  slug: forlab-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.forlab.io over streamable HTTP requiring an API key; 13 tools listed.
  name: ForLab Geo API MCP Server
  slug: forlab-geo
modified: '2026-12-25'
name: ForLab Geo API
nav: Providers
network: true
overview: 'ForLab Geo API publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Analyze API, Capabilities API, Contains API, and 11 more. Tagged areas include Company, Geocoding, Geospatial, Boundaries, and Timezone.


  The ForLab Geo API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ForLab Geo API''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: ForLab Geo API Plans Pricing
  plan_count: 4
  slug: forlab-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: ForLab Geo API Rate Limits
  slug: forlab-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ForLab Geo API API Rules
  rule_count: 43
  severity_counts:
    error: 30
    hint: 0
    info: 6
    warn: 7
  slug: forlab-io-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 78.6
      derived: 0
      marker_coverage: 78.6
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ForLab Geo API Authentication
  slug: forlab-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ForLab Geo API Domain Security
  slug: forlab-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: format-tabular-records
  slug: forlab-io-format-tabular-records
  url: https://artifacts.apis.io/forlab-io/skills/forlab-io-format-tabular-records.md
- name: look-up-postal-codes
  slug: forlab-io-look-up-postal-codes
  url: https://artifacts.apis.io/forlab-io/skills/forlab-io-look-up-postal-codes.md
- name: reverse-geocode-a-point
  slug: forlab-io-reverse-geocode-a-point
  url: https://artifacts.apis.io/forlab-io/skills/forlab-io-reverse-geocode-a-point.md
- name: walk-admin-hierarchy-and-boundary
  slug: forlab-io-walk-admin-hierarchy-and-boundary
  url: https://artifacts.apis.io/forlab-io/skills/forlab-io-walk-admin-hierarchy-and-boundary.md
slug: forlab-io
tags:
- Company
- Geocoding
- Geospatial
- Boundaries
- Timezone
- Postal Codes
- Reference Data
- MCP
website: https://api.forlab.io/docs/geo
---
