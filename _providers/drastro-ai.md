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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: DrAstro Agentic Access
  operation_count: 6
  slug: drastro-ai-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.drastro.ai/api/v1
  baseurl_source: declared
  description: The Public API from DrAstro, for public.
  name: DrAstro Public API
  slug: drastro-ai-public-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/drastro-ai/agentic-access/drastro-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/drastro-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/drastro-ai/rate-limits/drastro-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/drastro-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/drastro-ai/plans/drastro-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drastro-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/rules/drastro-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/drastro-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/json-ld/drastro-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/drastro-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/drastro-ai/vocabulary/drastro-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drastro-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/drastro-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/data-model/drastro-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/drastro-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/components/drastro-ai-components.yml
  title: ''
  type: Components
  url: components/drastro-ai-components.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/conventions/drastro-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/drastro-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/drastro-ai/authentication/drastro-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drastro-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/drastro-ai/scopes/drastro-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/drastro-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/lifecycle/drastro-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/drastro-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/errors/drastro-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/drastro-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/errors/drastro-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/drastro-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/drastro-ai/conformance/drastro-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drastro-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/drastro-ai/overlays/drastro-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/drastro-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/drastro-ai/llms/drastro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drastro-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/drastro-ai/mcp/drastro-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/drastro-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/drastro-ai/mcp/drastro-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/drastro-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/drastro-ai/well-known/drastro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drastro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/drastro-ai/hosts/drastro-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/drastro-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/drastro-ai/security/drastro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drastro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drastro.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://drastro.ai/developers/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://drastro.ai/mcp.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.drastro.ai/api/v1/public/astro/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://drastro.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drastro.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drastro.ai/privacy
- group: company
  title: ''
  type: About
  url: https://drastro.ai/about
- group: operate
  title: ''
  type: Support
  url: mailto:support@drastro.ai
- group: agent
  title: ''
  type: LLMsTxt
  url: https://drastro.ai/llms.txt
created: '2026-12-24'
description: DrAstro (also styled DrAstro Astrology) is an AI-assisted Vedic and Western astrology platform at drastro.ai, founded by Gaurav and Dr. Abhishek Pathre, offering free birth charts (kundali), horoscopes, Panchang and muhurta tools, and a flat-rate Chart Pass. For AI assistants it publishes a no-sign-in Vedic astrology calculation API and MCP server on api.drastro.ai (birth chart, birth-time window, sidereal versus tropical positions, day timings and muhurta windows), described by an OpenAPI document, plus agent skills and an llms.txt index.
image: https://drastro.ai/og-image.png
json_schemas:
- name: Response
  property_count: 2
  slug: drastro-ai-response
jsonld:
- class_count: 2
  name: Drastro Ai Context
  property_count: 3
  slug: drastro-ai-context
layout: provider
mcp_servers:
- description: DrAstro's no-sign-in, read-only Vedic astrology calculation MCP server (serverInfo name drastro-calc, title "DrAstro Vedic Astrology Calculator", version 1.1.0). Calculations use Swiss Ephemeris; no c
  name: DrAstro Vedic Astrology Calculator MCP Server
  slug: drastro-vedic-astrology-calculator-mcp-server
modified: '2026-12-24'
name: DrAstro
nav: Providers
network: true
overview: 'DrAstro publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Astrology, Vedic Astrology, Horoscopes, and Birth Charts.


  The DrAstro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DrAstro''s developer surface includes authentication, documentation, API reference, pricing, support, and 28 more developer resources.'
plans:
- name: DrAstro Plans Pricing
  plan_count: 3
  slug: drastro-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: DrAstro Rate Limits
  slug: drastro-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: DrAstro API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: drastro-ai-rules
scopes:
- name: DrAstro Scopes
  scope_count: 6
  slug: drastro-ai-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 69.9
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 19.0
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
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DrAstro Authentication
  slug: drastro-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DrAstro Domain Security
  slug: drastro-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: day-timings-panchang-muhurta
  slug: drastro-ai-day-timings-panchang-muhurta
  url: https://artifacts.apis.io/drastro-ai/skills/drastro-ai-day-timings-panchang-muhurta.md
- name: uncertain-birth-time-check
  slug: drastro-ai-uncertain-birth-time-check
  url: https://artifacts.apis.io/drastro-ai/skills/drastro-ai-uncertain-birth-time-check.md
- name: vedic-birth-chart-calculation
  slug: drastro-ai-vedic-birth-chart-calculation
  url: https://artifacts.apis.io/drastro-ai/skills/drastro-ai-vedic-birth-chart-calculation.md
- name: vedic-vs-western-sign
  slug: drastro-ai-vedic-vs-western-sign
  url: https://artifacts.apis.io/drastro-ai/skills/drastro-ai-vedic-vs-western-sign.md
slug: drastro-ai
tags:
- Company
- Astrology
- Vedic Astrology
- Horoscopes
- Birth Charts
- MCP
- AI Agents
website: https://drastro.ai/
---
