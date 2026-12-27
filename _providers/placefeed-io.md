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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Placefeed Agentic Access
  operation_count: 8
  slug: placefeed-io-agentic-access
  summary_line: 8 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://placefeed.io
  baseurl_source: declared
  description: Your credit balance and API keys.
  name: Placefeed Account API
  slug: placefeed-io-account-api
- baseURL: https://placefeed.io
  baseurl_source: declared
  description: Credit packs and custom amounts.
  name: Placefeed Billing API
  slug: placefeed-io-billing-api
- baseURL: https://placefeed.io
  baseurl_source: declared
  description: Cover a whole area in the background and fetch the results when it is done.
  name: Placefeed Jobs API
  slug: placefeed-io-jobs-api
- baseURL: https://placefeed.io
  baseurl_source: declared
  description: Search businesses and read their websites for contacts.
  name: Placefeed Places API
  slug: placefeed-io-places-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/placefeed-io/agentic-access/placefeed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/placefeed-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/placefeed-io/rate-limits/placefeed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/placefeed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/placefeed-io/plans/placefeed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/placefeed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/rules/placefeed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/placefeed-io-rules.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/json-ld/placefeed-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/placefeed-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/placefeed-io/vocabulary/placefeed-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/placefeed-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/placefeed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/data-model/placefeed-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/placefeed-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/conventions/placefeed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/placefeed-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/placefeed-io/sandbox/placefeed-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/placefeed-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/lifecycle/placefeed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/placefeed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/errors/placefeed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/placefeed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/placefeed-io/conformance/placefeed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/placefeed-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/placefeed-io/overlays/placefeed-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/placefeed-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/placefeed-io/mcp/placefeed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/placefeed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/placefeed-io/mcp/placefeed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/placefeed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/placefeed-io/well-known/placefeed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/placefeed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/placefeed-io/hosts/placefeed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/placefeed-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/placefeed-io/integrations/placefeed-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/placefeed-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/placefeed-io/authentication/placefeed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/placefeed-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://placefeed.io/
- group: auth
  href: https://artifacts.apis.io/placefeed-io/security/placefeed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/placefeed-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://placefeed.io/docs
- group: build
  title: ''
  type: Integrations
  url: https://placefeed.io/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://placefeed.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://placefeed.io/signup
- group: start
  title: ''
  type: Login
  url: https://placefeed.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://placefeed.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://placefeed.io/privacy
- group: other
  title: ''
  type: RefundPolicy
  url: https://placefeed.io/refunds
- group: operate
  title: ''
  type: Support
  url: mailto:support@placefeed.io
created: '2026-12-25'
description: Placefeed is a local business data API. You search a business category in any area and get back phone numbers, websites, opening hours and ratings as JSON, plus contact emails read from each business's own website. It is offered as a REST API and as a remote MCP server at api.placefeed.io/mcp for Claude, Cursor and other AI assistants. It also has integration guides for n8n, Make, Zapier and Clay, and is priced pay-per-result.
image: https://placefeed.io/apple-touch-icon.png
json_schemas:
- name: Account
  property_count: 4
  slug: placefeed-io-account
- name: EnrichRequest
  property_count: 1
  slug: placefeed-io-enrich-request
- name: EnrichResponse
  property_count: 4
  slug: placefeed-io-enrich-response
- name: Job
  property_count: 12
  slug: placefeed-io-job
- name: SearchRequest
  property_count: 9
  slug: placefeed-io-search-request
- name: SearchResponse
  property_count: 5
  slug: placefeed-io-search-response
jsonld:
- class_count: 10
  name: Placefeed Io Context
  property_count: 50
  slug: placefeed-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server run by Placefeed, listed in the official MCP Registry as io.placefeed/places (versions 1.0.0 and 1.0.1, transport streamable-http). The provider documents it as "one address
  name: Placefeed MCP Server
  slug: placefeed-mcp-server
modified: '2026-12-25'
name: Placefeed
nav: Providers
network: true
overview: 'Placefeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Billing API, Jobs API, and 1 more. Tagged areas include Company, Local Business Data, Places, Lead Generation, and Business Listings.


  The Placefeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Placefeed''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, support, and 25 more developer resources.'
plans:
- name: Placefeed Plans Pricing
  plan_count: 5
  slug: placefeed-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Placefeed Rate Limits
  slug: placefeed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Placefeed API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 1
  slug: placefeed-io-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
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
    contract_quality: 75.7
    developer_ergonomics: 34.3
    discoverability: 68.3
    operational_transparency: 19.0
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
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Placefeed Authentication
  slug: placefeed-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Placefeed Domain Security
  slug: placefeed-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: area-job
  slug: placefeed-io-area-job
  url: https://artifacts.apis.io/placefeed-io/skills/placefeed-io-area-job.md
- name: enrich-business-website
  slug: placefeed-io-enrich-business-website
  url: https://artifacts.apis.io/placefeed-io/skills/placefeed-io-enrich-business-website.md
- name: search-local-businesses
  slug: placefeed-io-search-local-businesses
  url: https://artifacts.apis.io/placefeed-io/skills/placefeed-io-search-local-businesses.md
slug: placefeed-io
tags:
- Company
- Local Business Data
- Places
- Lead Generation
- Business Listings
- MCP
- Geolocation
website: https://placefeed.io/
---
