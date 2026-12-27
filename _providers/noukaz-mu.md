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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: false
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
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Noukaz Agentic Access
  operation_count: 9
  slug: noukaz-mu-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: Keyless remote MCP server (Streamable HTTP, protocol 2025-06-18) giving read-only access to Noukaz.mu public data. On 2026-12-24 tools/list returned five tools - search_listings, get_listing, market_p
  name: Noukaz MCP Server
  slug: noukaz-mcp-server
- baseURL: https://noukaz.mu
  baseurl_source: declared
  description: The Agence API from Noukaz, for agence.
  name: Noukaz Agence API
  slug: noukaz-mu-agence-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/noukaz-mu/agentic-access/noukaz-mu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noukaz-mu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/noukaz-mu/rate-limits/noukaz-mu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/noukaz-mu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/noukaz-mu/plans/noukaz-mu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noukaz-mu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/rules/noukaz-mu-rules.yml
  title: ''
  type: Spectral
  url: rules/noukaz-mu-rules.yml
- group: agent
  href: https://artifacts.apis.io/noukaz-mu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/conventions/noukaz-mu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/noukaz-mu-conventions.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/conventions/noukaz-mu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noukaz-mu-conventions.yml
- group: start
  href: https://artifacts.apis.io/noukaz-mu/sandbox/noukaz-mu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/noukaz-mu-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/noukaz-mu/security/noukaz-mu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/noukaz-mu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/lifecycle/noukaz-mu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/noukaz-mu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/errors/noukaz-mu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/noukaz-mu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/errors/noukaz-mu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noukaz-mu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noukaz-mu/conformance/noukaz-mu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noukaz-mu-conformance.yml
- group: other
  href: https://artifacts.apis.io/noukaz-mu/overlays/noukaz-mu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/noukaz-mu-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/noukaz-mu/llms/noukaz-mu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noukaz-mu-llms.txt
- group: build
  href: https://artifacts.apis.io/noukaz-mu/mcp/noukaz-mu-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/noukaz-mu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/noukaz-mu/mcp/noukaz-mu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noukaz-mu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/noukaz-mu/well-known/noukaz-mu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noukaz-mu-security.txt
- group: agent
  href: https://artifacts.apis.io/noukaz-mu/well-known/noukaz-mu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noukaz-mu-well-known.yml
- group: other
  href: https://artifacts.apis.io/noukaz-mu/hosts/noukaz-mu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noukaz-mu-hosts.yml
- group: build
  href: https://artifacts.apis.io/noukaz-mu/integrations/noukaz-mu-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noukaz-mu-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/noukaz-mu/vendors/noukaz-mu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/noukaz-mu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/noukaz-mu/authentication/noukaz-mu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noukaz-mu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noukaz-mu/security/noukaz-mu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noukaz-mu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noukaz-mu/security/noukaz-mu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noukaz-mu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noukaz.mu/
- group: docs
  title: ''
  type: Documentation
  url: https://noukaz.mu/ai-connector/
- group: company
  title: ''
  type: Blog
  url: https://noukaz.mu/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://noukaz.mu/for-estate-agents/
- group: operate
  title: ''
  type: Support
  url: https://noukaz.mu/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://noukaz.mu/guides/faq/
- group: company
  title: ''
  type: About
  url: https://noukaz.mu/about/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://noukaz.mu/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noukaz.mu/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noukaz.mu/politique-confidentialite/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://noukaz.mu/mentions-legales/
created: '2026-12-24'
description: Noukaz (Noukaz.mu) is a property portal for Mauritius, published by EVENT'UALLY LTD (Albion, Mauritius). It lists houses, apartments, land and commercial premises for sale, long-term rent and short-term rent, with one listing per real property, an online valuation, asking-price statistics, a directory of Mauritian estate agencies and guides to Mauritian property law, in English and French. Its AI connector is a keyless remote MCP server (Streamable HTTP) at https://noukaz.mu/mcp exposing read-only tools over the public listing data. Estate agencies' software can also use a keyed Agency API (OpenAPI 3.1) at https://noukaz.mu/api/agence/.
image: https://noukaz.mu/static/img/noukaz-social-card.a4773340fa76.png
layout: provider
mcp_servers:
- description: Remote MCP server (Streamable HTTP) run by Noukaz.mu, the Mauritius property portal. It needs no key and gives read-only access to public data. It covers published listings, median asking prices by ar
  name: Noukaz MCP Server
  slug: noukaz-mcp-server
modified: '2026-12-24'
name: Noukaz
nav: Providers
network: true
overview: 'Noukaz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agence API, and 1 more. Tagged areas include Company, Real Estate, Property Listings, Mauritius, and MCP.


  The Noukaz catalog on APIs.io includes 1 Spectral governance ruleset.


  Noukaz''s developer surface includes sandbox, authentication, documentation, engineering blog, pricing, support, FAQ, and 29 more developer resources.'
plans:
- name: Noukaz Plans Pricing
  plan_count: 3
  slug: noukaz-mu-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Noukaz Rate Limits
  slug: noukaz-mu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Noukaz API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: noukaz-mu-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 36.6
    discoverability: 85.0
    operational_transparency: 28.6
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
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Noukaz Authentication
  slug: noukaz-mu-authentication
  summary_line: http/none · 2 schemes
- kind: domain-security
  name: Noukaz Domain Security
  slug: noukaz-mu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Noukaz Vulnerability Disclosure
  slug: noukaz-mu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: noukaz-handle-leads
  slug: noukaz-mu-handle-leads
  url: https://artifacts.apis.io/noukaz-mu/skills/noukaz-mu-handle-leads.md
- name: noukaz-manage-appointments
  slug: noukaz-mu-manage-appointments
  url: https://artifacts.apis.io/noukaz-mu/skills/noukaz-mu-manage-appointments.md
- name: noukaz-sync-listings
  slug: noukaz-mu-sync-listings
  url: https://artifacts.apis.io/noukaz-mu/skills/noukaz-mu-sync-listings.md
slug: noukaz-mu
tags:
- Company
- Real Estate
- Property Listings
- Mauritius
- MCP
- Property Valuation
website: https://noukaz.mu/
---
