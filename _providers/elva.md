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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 43.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, no-auth REST API for scoring OpenAPI documents. GET /api/review/checks returns the full set of checks; POST /api/review scores a submitted OpenAPI document with category scores, per-check brea
  name: Spec Scoring API
  slug: spec-scoring-api
artifact_total: 11
asyncapis:
- description: ''
  name: Elva Webhooks
  slug: elva-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://getelva.ai
- group: auth
  href: https://artifacts.apis.io/elva/security/elva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elva/security/elva-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/elva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elva/security/elva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elva-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/elva/security/elva-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elva-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elva/security/elva-trust-center.yml
  title: ''
  type: Compliance
  url: security/elva-trust-center.yml
- group: design
  href: https://artifacts.apis.io/elva/conformance/elva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elva-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elva/well-known/elva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elva-well-known.yml
- group: agent
  href: https://artifacts.apis.io/elva/mcp/elva-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elva-mcp.yml
- group: agent
  href: https://artifacts.apis.io/elva/llms/elva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elva-llms.txt
- group: auth
  href: https://artifacts.apis.io/elva/authentication/elva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elva-authentication.yml
- group: design
  href: https://artifacts.apis.io/elva/conventions/elva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elva-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/elva/plans/elva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elva/rate-limits/elva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elva-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/elva/asyncapi/elva-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/elva-webhooks.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://getelva.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://getelva.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getelva.ai/get-started/quickstart-repo-to-mcp
- group: start
  title: ''
  type: SignUp
  url: https://getelva.ai/waitlist
- group: start
  title: ''
  type: Login
  url: https://app.getelva.ai
- group: other
  href: https://artifacts.apis.io/elva/compliance/elva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elva-compliance.yml
created: '2026-09-06'
description: 'API management platform for the agentic era: reads repos to build an API catalog, enforces per-audience contracts, generates tests, and turns APIs into governed, hosted MCP servers for AI agents. Built by Theneo. Exposes a public no-auth OpenAPI scoring REST API and an llms.txt.'
finops:
- has_sources: true
  method: derived
  name: Elva Finops
  primary_unit: workspace
  service_category: ''
  slug: elva-finops
  template: false
image: https://getelva.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at app.getelva.ai requiring OAuth.
  name: Elva MCP
  slug: elva-mcp
modified: '2026-09-07'
name: Elva
nav: Providers
network: true
overview: 'Elva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Management, MCP Server, MCP Logs, MCP Insights, and API Client.


  The Elva catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Elva''s developer surface includes authentication, pricing, engineering blog, getting-started guide, signup flow, and 16 more developer resources.'
plans:
- name: Elva Plans Pricing
  plan_count: 4
  slug: elva-plans-pricing
- name: Elva Price Estimates
  plan_count: 0
  slug: elva-price-estimates
random_paper: 24
rate_limits:
- limit_count: 3
  name: Elva Rate Limits
  slug: elva-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 41.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 43.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elva/elva-2026-10-11T104131.png
security:
- kind: authentication
  name: Elva Authentication
  slug: elva-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Elva Domain Security
  slug: elva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elva Vulnerability Disclosure
  slug: elva-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Elva Trust Center
  slug: elva-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 27701
slug: elva
tags:
- API Management
- MCP Server
- MCP Logs
- MCP Insights
- API Client
- API Contract
- API Governance
- API Discovery
- OpenAPI
- API Testing
- Developer Tools
- AI Agent Infrastructure
website: https://getelva.ai
---
