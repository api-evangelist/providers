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
  - scopes
  - rate-limits
  - security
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Karma Jyotisha Agentic Access
  operation_count: 33
  slug: karmajyotisha-com-agentic-access
  summary_line: 33 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server exposing the same Vedic astrology calculations to AI agents; the endpoint answers anonymous JSON-RPC with 401 and a Bearer challenge pointing at its OAuth protected-resource metadata
  name: Karma Astrology MCP Server
  slug: karma-astrology-mcp-server
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Charts API from Karma Jyotisha, for charts.
  name: Karma Jyotisha Charts API
  slug: karmajyotisha-com-charts-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Jaimini, KP and special points API from Karma Jyotisha, for jaimini, kp and special points.
  name: Karma Jyotisha Jaimini, KP and special points API
  slug: karmajyotisha-com-jaimini-kp-and-special-points-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Matching API from Karma Jyotisha, for matching.
  name: Karma Jyotisha Matching API
  slug: karmajyotisha-com-matching-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Panchang and muhurta API from Karma Jyotisha, for panchang and muhurta.
  name: Karma Jyotisha Panchang and muhurta API
  slug: karmajyotisha-com-panchang-and-muhurta-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Setup API from Karma Jyotisha, for setup.
  name: Karma Jyotisha Setup API
  slug: karmajyotisha-com-setup-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Strength API from Karma Jyotisha, for strength.
  name: Karma Jyotisha Strength API
  slug: karmajyotisha-com-strength-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Timing API from Karma Jyotisha, for timing.
  name: Karma Jyotisha Timing API
  slug: karmajyotisha-com-timing-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Usage API from Karma Jyotisha, for usage.
  name: Karma Jyotisha Usage API
  slug: karmajyotisha-com-usage-api
- baseURL: https://karmajyotisha.com
  baseurl_source: declared
  description: The Yogas and doshas API from Karma Jyotisha, for yogas and doshas.
  name: Karma Jyotisha Yogas and doshas API
  slug: karmajyotisha-com-yogas-and-doshas-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/karmajyotisha-com/agentic-access/karmajyotisha-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karmajyotisha-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/karmajyotisha-com/rate-limits/karmajyotisha-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karmajyotisha-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/karmajyotisha-com/plans/karmajyotisha-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karmajyotisha-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/rules/karmajyotisha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/karmajyotisha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/json-ld/karmajyotisha-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/karmajyotisha-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/vocabulary/karmajyotisha-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/karmajyotisha-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/karmajyotisha-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/data-model/karmajyotisha-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karmajyotisha-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/conventions/karmajyotisha-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/karmajyotisha-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/karmajyotisha-com/scopes/karmajyotisha-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/karmajyotisha-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/errors/karmajyotisha-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karmajyotisha-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karmajyotisha-com/conformance/karmajyotisha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karmajyotisha-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/karmajyotisha-com/overlays/karmajyotisha-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/karmajyotisha-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/karmajyotisha-com/llms/karmajyotisha-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karmajyotisha-com-llms.txt
- group: build
  href: https://artifacts.apis.io/karmajyotisha-com/mcp/karmajyotisha-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/karmajyotisha-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/karmajyotisha-com/mcp/karmajyotisha-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/karmajyotisha-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/karmajyotisha-com/well-known/karmajyotisha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karmajyotisha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/karmajyotisha-com/hosts/karmajyotisha-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/karmajyotisha-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/karmajyotisha-com/integrations/karmajyotisha-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/karmajyotisha-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/karmajyotisha-com/vendors/karmajyotisha-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/karmajyotisha-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/karmajyotisha-com/authentication/karmajyotisha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karmajyotisha-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/karmajyotisha-com/security/karmajyotisha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karmajyotisha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karmajyotisha.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://karmajyotisha.com/mcp-and-api-for-vedic-astrology/
- group: docs
  title: ''
  type: Documentation
  url: https://karmajyotisha.com/mcp-and-api-for-vedic-astrology/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://karmajyotisha.com/mcp-and-api-for-vedic-astrology/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://karmajyotisha.com/mcp-and-api-for-vedic-astrology/#pricing
- group: company
  title: ''
  type: Blog
  url: https://karmajyotisha.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://karmajyotisha.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karmajyotisha.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karmajyotisha.com/privacy
created: '2026-12-24'
description: Karma Jyotisha is a Vedic (Jyotisha) astrology calculation service based on the methods of the Brhat Parasara Hora Sastra, computed with an astronomical ephemeris and the Lahiri ayanamsha. It returns birth charts (D1 and divisional charts), dasha periods, yogas, doshas, kundli matching, daily panchang, festival dates and muhurta windows in English and Hindi, and is offered as a ChatGPT app, a remote MCP server and a REST API described by an OpenAPI 3.1 file. The site describes it as a reflection tool rather than a prediction service, and it sells no gemstones or remedies.
image: https://karmajyotisha.com/assets/karma-og.png?v=20261026
json_schemas:
- name: Usage
  property_count: 2
  slug: karmajyotisha-com-usage
jsonld:
- class_count: 2
  name: Karmajyotisha Com Context
  property_count: 4
  slug: karmajyotisha-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at karmajyotisha.com over HTTP requiring OAuth; 6 tools listed.
  name: Karma Jyotisha MCP server
  slug: karma
modified: '2026-12-24'
name: Karma Jyotisha
nav: Providers
network: true
overview: 'Karma Jyotisha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Charts API, Jaimini, KP and special points API, Matching API, and 7 more. Tagged areas include Company, Astrology, Vedic Astrology, Kundli, and Panchang.


  The Karma Jyotisha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Karma Jyotisha''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 25 more developer resources.'
plans:
- name: Karma Jyotisha Plans Pricing
  plan_count: 3
  slug: karmajyotisha-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Karma Jyotisha Rate Limits
  slug: karmajyotisha-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Karma Jyotisha API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 9
  slug: karmajyotisha-com-rules
scopes:
- name: Karma Jyotisha Scopes
  scope_count: 1
  slug: karmajyotisha-com-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.86
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Karma Jyotisha Authentication
  slug: karmajyotisha-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Karma Jyotisha Domain Security
  slug: karmajyotisha-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: birth-chart-reading
  slug: karmajyotisha-com-birth-chart-reading
  url: https://artifacts.apis.io/karmajyotisha-com/skills/karmajyotisha-com-birth-chart-reading.md
- name: daily-panchang-and-muhurta
  slug: karmajyotisha-com-daily-panchang-and-muhurta
  url: https://artifacts.apis.io/karmajyotisha-com/skills/karmajyotisha-com-daily-panchang-and-muhurta.md
- name: kundli-matching
  slug: karmajyotisha-com-kundli-matching
  url: https://artifacts.apis.io/karmajyotisha-com/skills/karmajyotisha-com-kundli-matching.md
slug: karmajyotisha-com
tags:
- Company
- Astrology
- Vedic Astrology
- Kundli
- Panchang
- MCP
- REST API
- OpenAPI
website: https://karmajyotisha.com
---
