---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: templated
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
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ollynk Agentic Access
  operation_count: 12
  slug: ollynk-io-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- description: 'Official remote MCP server for operating an Ollynk business from ChatGPT, Claude, Cursor, VS Code, Codex and other MCP clients: business metrics, schedules and bookings, clients, catalog (classes, ser'
  name: Ollynk MCP Server
  slug: ollynk-mcp-server
- description: Back-office REST API for custom integrations covering clients, bookings, sales, catalog and reports. Available on the Business and Enterprise plans; credentials and documentation are requested from Ol
  name: Ollynk REST API
  slug: ollynk-rest-api
- baseURL: https://admin.ollynk.io/api
  baseurl_source: declared
  description: The Catalog API from Ollynk, for catalog.
  name: Ollynk Catalog API
  slug: ollynk-io-catalog-api
- baseURL: https://admin.ollynk.io/api
  baseurl_source: declared
  description: The CRM API from Ollynk, for crm.
  name: Ollynk CRM API
  slug: ollynk-io-crm-api
artifact_total: 14
common:
- group: other
  title: ''
  type: Leadership
  url: https://ollynk.io/en/platform/team/
- group: auth
  href: https://artifacts.apis.io/ollynk-io/scopes/ollynk-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ollynk-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ollynk-io/agentic-access/ollynk-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ollynk-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ollynk-io/plans/ollynk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ollynk-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/rules/ollynk-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ollynk-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/vocabulary/ollynk-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ollynk-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ollynk-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/components/ollynk-io-components.yml
  title: ''
  type: Components
  url: components/ollynk-io-components.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/conventions/ollynk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ollynk-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/lifecycle/ollynk-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ollynk-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/errors/ollynk-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ollynk-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ollynk-io/conformance/ollynk-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ollynk-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ollynk-io/llms/ollynk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ollynk-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ollynk-io/mcp/ollynk-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ollynk-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ollynk-io/mcp/ollynk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ollynk-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ollynk-io/well-known/ollynk-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ollynk-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ollynk-io/hosts/ollynk-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ollynk-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ollynk-io/integrations/ollynk-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ollynk-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ollynk-io/packages/ollynk-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ollynk-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ollynk-io/packages/ollynk-io-packages.yml
  title: ''
  type: Packages
  url: packages/ollynk-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ollynk-io/authentication/ollynk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ollynk-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ollynk-io/security/ollynk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ollynk-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ollynk.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ollynk.io/en/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://ollynk.io/en/developers/public-api/
- group: docs
  title: ''
  type: APIReference
  url: https://ollynk.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://ollynk.io/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ollynk.io/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ollynk.io/en/terms/
- group: start
  title: ''
  type: Login
  url: https://admin.ollynk.io
- group: operate
  title: ''
  type: Support
  url: https://ollynk.io/en/faq/
- group: company
  title: ''
  type: Blog
  url: https://ollynk.io/en/resources/articles/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ollynk.io/en/privacy/
created: '2026-12-25'
description: Ollynk (formerly EZFit) is an all-in-one management platform for wellness businesses in Latin America — fitness, yoga, pilates, cycling and crossfit studios, salons, spas, space rentals, events and on-demand content — operated by Servicios Digitales GO1 SA de CV in Mexico City. It covers bookings with waitlists, memberships and class packs with automatic billing, point of sale, local payments, coach payroll, CRM, WhatsApp AI and analytics. For developers it publishes an open, read-only public API with an OpenAPI 3.1 contract and a Booking SDK for building a studio's own booking site, an official remote MCP server (Streamable HTTP, OAuth 2.1 + PKCE) for operating the business from AI assistants, and a back-office REST API available on Business and Enterprise plans.
image: https://ollynk.io/brand/ollynk-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at admin.ollynk.io over streamable HTTP requiring OAuth; 56 tools listed.
  name: Ollynk MCP
  slug: ollynk-mcp
modified: '2026-12-25'
name: Ollynk
nav: Providers
network: true
overview: 'Ollynk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, CRM API, and 2 more. Tagged areas include Company, Fitness, Wellness, Booking, and Scheduling.


  The Ollynk catalog on APIs.io includes 1 Spectral governance ruleset.


  Ollynk''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, and 27 more developer resources.'
plans:
- name: Ollynk Plans Pricing
  plan_count: 5
  slug: ollynk-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Ollynk Rate Limits
  slug: ollynk-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Ollynk API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: ollynk-io-rules
scopes:
- name: Ollynk Scopes
  scope_count: 1
  slug: ollynk-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 52.9
    discoverability: 70.0
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ollynk Authentication
  slug: ollynk-io-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Ollynk Domain Security
  slug: ollynk-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: build-studio-booking-page
  slug: ollynk-io-build-studio-booking-page
  url: https://artifacts.apis.io/ollynk-io/skills/ollynk-io-build-studio-booking-page.md
- name: capture-studio-lead
  slug: ollynk-io-capture-studio-lead
  url: https://artifacts.apis.io/ollynk-io/skills/ollynk-io-capture-studio-lead.md
slug: ollynk-io
tags:
- Company
- Fitness
- Wellness
- Booking
- Scheduling
- Membership
- Studio Management
- MCP
- Latin America
- Mexico
website: https://ollynk.io/
---
