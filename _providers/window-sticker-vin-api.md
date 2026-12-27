---
access_model:
  confidence: high
  label: Free API key, paid plans
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - https://windowsticker.org/llms.txt
  - https://windowsticker.org/api-keys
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Window Sticker VIN API Agentic Access
  operation_count: 4
  slug: window-sticker-vin-api-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://windowsticker.org
  baseurl_source: declared
  description: Returns the manufacturer's original window sticker PDF for a VIN (GET /api/sticker/{vin}); declared keyless in the OpenAPI.
  name: Window Sticker VIN API Sticker API
  slug: window-sticker-vin-api-sticker-api
- baseURL: https://windowsticker.org
  baseurl_source: declared
  description: Decodes a VIN and reports window-sticker availability (GET /api/v1/vin/{vin}), with batch lookups, watches and webhooks on Pro and Scale; requires an API key since 2026-12-02.
  name: Window Sticker VIN API Vin API
  slug: window-sticker-vin-api-vin-api
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/window-sticker-vin-api/integrations/window-sticker-vin-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/window-sticker-vin-api-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/window-sticker-vin-api/agentic-access/window-sticker-vin-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/window-sticker-vin-api-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/rules/window-sticker-vin-api-rules.yml
  title: ''
  type: Spectral
  url: rules/window-sticker-vin-api-rules.yml
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/json-ld/window-sticker-vin-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/window-sticker-vin-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/vocabulary/window-sticker-vin-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/window-sticker-vin-api-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/window-sticker-vin-api/llms/window-sticker-vin-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/window-sticker-vin-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/window-sticker-vin-api/mcp/window-sticker-vin-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/window-sticker-vin-api-mcp.yml
- group: other
  href: https://artifacts.apis.io/window-sticker-vin-api/hosts/window-sticker-vin-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/window-sticker-vin-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/window-sticker-vin-api/vendors/window-sticker-vin-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/window-sticker-vin-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://windowsticker.org/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://windowsticker.org/api-keys
- group: start
  title: ''
  type: SignUp
  url: https://windowsticker.org/api-keys
- group: other
  href: https://artifacts.apis.io/window-sticker-vin-api/overlays/window-sticker-vin-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/window-sticker-vin-api-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://windowsticker.org/
- group: docs
  title: ''
  type: Documentation
  url: https://windowsticker.org/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://windowsticker.org/api-docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://windowsticker.org/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://windowsticker.org/status
- group: agent
  title: ''
  type: LLMsTxt
  url: https://windowsticker.org/llms.txt
- group: agent
  href: https://artifacts.apis.io/window-sticker-vin-api/well-known/window-sticker-vin-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/window-sticker-vin-api-well-known.yml
- group: auth
  href: https://artifacts.apis.io/window-sticker-vin-api/authentication/window-sticker-vin-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/window-sticker-vin-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/conventions/window-sticker-vin-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/window-sticker-vin-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/lifecycle/window-sticker-vin-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/window-sticker-vin-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/window-sticker-vin-api/conformance/window-sticker-vin-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/window-sticker-vin-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/window-sticker-vin-api/security/window-sticker-vin-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/window-sticker-vin-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/window-sticker-vin-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/window-sticker-vin-api/rate-limits/window-sticker-vin-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/window-sticker-vin-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/window-sticker-vin-api/plans/window-sticker-vin-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/window-sticker-vin-api-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/window-sticker-vin-api/terms/window-sticker-vin-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/window-sticker-vin-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/window-sticker-vin-api/privacy/window-sticker-vin-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/window-sticker-vin-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/window-sticker-vin-api/eligibility/window-sticker-vin-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/window-sticker-vin-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/window-sticker-vin-api/ai-preferences/window-sticker-vin-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/window-sticker-vin-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/window-sticker-vin-api/data-license/window-sticker-vin-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/window-sticker-vin-api-data-license.yml
created: '2026-09-19'
description: A VIN-lookup service that returns the original factory window sticker (Monroney label) PDF plus an NHTSA vPIC specification decode for a 17-character US VIN, with decoded vehicle specs, EPA fuel economy, crash ratings and recalls over a CORS-enabled JSON API. Since December 2, 2026 the REST API at https://windowsticker.org/api/v1 requires an API key (Bearer or X-API-Key), issued with an email address at https://windowsticker.org/api-keys on a free plan or one of four paid monthly plans (Options, Team, Pro, Scale) priced by stickers found per month; Pro and Scale add batch lookups and webhooks. Factory PDFs cover the Ford, GM, Stellantis, Subaru, Kia, Hyundai, Genesis, Toyota, Lexus, Nissan, Infiniti and Mitsubishi brands; every other make still returns a specification decode. A remote MCP server at https://windowsticker.org/mcp exposes the same lookup to agents, with a separate keyless allowance per IP address per day.
image: https://windowsticker.org/og.png
json_schemas:
- name: VinResponse
  property_count: 5
  slug: window-sticker-vin-api-vin-response
jsonld:
- class_count: 1
  name: Window Sticker Vin Api Context
  property_count: 5
  slug: window-sticker-vin-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at windowsticker.org requiring an API key; 3 tools listed.
  name: Window Sticker VIN API MCP Server
  slug: windowsticker
modified: '2026-12-18'
name: Window Sticker VIN API
nav: Providers
network: true
overview: 'Window Sticker VIN API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Sticker API and Vin API. Tagged areas include Automotive, Vehicle Data, VIN Decoding, Monroney, and Window sticker.


  The Window Sticker VIN API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Window Sticker VIN API''s developer surface includes pricing, signup flow, documentation, API reference, authentication, and 28 more developer resources.'
plans:
- name: Window Sticker VIN API Plans Pricing
  plan_count: 5
  slug: window-sticker-vin-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 10
  name: Window Sticker VIN API Rate Limits
  slug: window-sticker-vin-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Window Sticker VIN API API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 4
  slug: window-sticker-vin-api-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.76
  coverage:
    artifact_dirs: 36
    catalog_earned: 74.2
    catalog_earned_first_party: 24.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 67.7
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 42.9
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/window-sticker-vin-api/window-sticker-vin-api-2026-10-11T194432.png
security:
- kind: authentication
  name: Window Sticker VIN API Authentication
  slug: window-sticker-vin-api-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Window Sticker VIN API Domain Security
  slug: window-sticker-vin-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lookup-window-sticker
  slug: window-sticker-vin-api-lookup-window-sticker
  url: https://artifacts.apis.io/window-sticker-vin-api/skills/window-sticker-vin-api-lookup-window-sticker.md
slug: window-sticker-vin-api
tags:
- Automotive
- Vehicle Data
- VIN Decoding
- Monroney
- Window sticker
- Government open data
- Auto Retail
- Dealer tooling
website: https://windowsticker.org/
---
