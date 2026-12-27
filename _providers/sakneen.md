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
  - rate-limits
  - security
  - sandbox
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Sakneen Agentic Access
  operation_count: 12
  slug: sakneen-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server that gives AI assistants such as Claude permission-aware, read-only access to an organization''s Sakneen data: units, compounds, leads, clients, reservations and payments, plus'
  name: Sakneen MCP Connector
  slug: sakneen-mcp-connector
- baseURL: https://your-assigned-api-host.invalid
  baseurl_source: declared
  description: Operations related to compound/project management
  name: Sakneen Compounds API
  slug: sakneen-compounds-api
- baseURL: https://your-assigned-api-host.invalid
  baseurl_source: declared
  description: API health and status monitoring
  name: Sakneen Health API
  slug: sakneen-health-api
- baseURL: https://your-assigned-api-host.invalid
  baseurl_source: declared
  description: Operations related to lead management
  name: Sakneen Leads API
  slug: sakneen-leads-api
- baseURL: https://your-assigned-api-host.invalid
  baseurl_source: declared
  description: Operations for external reservation upserts and reservation webhook updates
  name: Sakneen Reservations API
  slug: sakneen-reservations-api
- baseURL: https://your-assigned-api-host.invalid
  baseurl_source: declared
  description: Operations related to property unit management
  name: Sakneen Units API
  slug: sakneen-units-api
artifact_total: 18
asyncapis:
- description: ''
  name: Sakneen Webhooks Catalog
  slug: sakneen-webhooks-catalog
common:
- group: agent
  href: https://artifacts.apis.io/sakneen/agentic-access/sakneen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sakneen-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sakneen/plans/sakneen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sakneen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sakneen/rules/sakneen-rules.yml
  title: ''
  type: Spectral
  url: rules/sakneen-rules.yml
- group: design
  href: https://artifacts.apis.io/sakneen/vocabulary/sakneen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sakneen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sakneen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sakneen/asyncapi/sakneen-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/sakneen-webhooks-catalog.yml
- group: operate
  href: https://artifacts.apis.io/sakneen/changelog/sakneen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sakneen-changelog.yml
- group: design
  href: https://artifacts.apis.io/sakneen/conventions/sakneen-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sakneen-conventions.yml
- group: design
  href: https://artifacts.apis.io/sakneen/conventions/sakneen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sakneen-conventions.yml
- group: start
  href: https://artifacts.apis.io/sakneen/sandbox/sakneen-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sakneen-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/sakneen/scopes/sakneen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sakneen-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.sakneen.com/developers/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sakneen.com/
- group: design
  href: https://artifacts.apis.io/sakneen/lifecycle/sakneen-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sakneen-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sakneen/errors/sakneen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sakneen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sakneen/conformance/sakneen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sakneen-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sakneen/llms/sakneen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sakneen-llms.txt
- group: build
  href: https://artifacts.apis.io/sakneen/mcp/sakneen-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sakneen-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sakneen/mcp/sakneen-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sakneen-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sakneen/well-known/sakneen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sakneen-well-known.yml
- group: other
  href: https://artifacts.apis.io/sakneen/hosts/sakneen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sakneen-hosts.yml
- group: build
  href: https://artifacts.apis.io/sakneen/integrations/sakneen-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sakneen-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sakneen/vendors/sakneen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sakneen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sakneen/authentication/sakneen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sakneen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sakneen/security/sakneen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sakneen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sakneen.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sakneen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sakneen.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sakneen.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sakneen.com/docs/tutorial-basics/quick-start
- group: docs
  title: Developers overview
  type: Documentation
  url: https://www.sakneen.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://www.sakneen.com/resources/blog/
- group: docs
  title: Guides
  type: Documentation
  url: https://www.sakneen.com/resources/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sakneen.com/pricing/
- group: commercial
  title: Broker pricing
  type: Pricing
  url: https://www.sakneen.com/products/brokers/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.sakneen.com/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sakneen.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sakneen.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sakneen.com/company/press/
- group: operate
  title: ''
  type: Contact
  url: https://www.sakneen.com/company/contact/
- group: auth
  title: ''
  type: Security
  url: https://www.sakneen.com/platform/security/
- group: auth
  title: ''
  type: Trust
  url: https://www.sakneen.com/company/trust/
- group: build
  title: ''
  type: Integrations
  url: https://www.sakneen.com/platform/integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sakneen
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sakneen.com/developers/changelog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sakneen/
- group: build
  title: ''
  type: PostmanCollection
  url: https://developers.sakneen.com/api/postman.collection.json
- group: design
  title: ''
  type: Webhooks
  url: https://developers.sakneen.com/docs/outbound-webhooks/overview
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sakneen.com/legal/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.sakneen.com/platform/security/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.sakneen.com/legal/dpa/
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.sakneen.com/platform/security/
created: '2026-12-23'
description: Sakneen is a Y Combinator-backed real estate sales platform for property developers and brokerages in Egypt and the wider region, built around one digital "unit record" per home that carries inventory, availability, offers, reservations, instalment schedules and collections. Its developer platform offers a REST External API (v1.0) for leads, units, compounds and reservations authenticated with an api-key header on a customer-assigned host, signed outbound webhooks for client, lead, unit, reservation, contract, EOI, payment-plan and wallet events, and a hosted, OAuth-protected, read-only MCP connector at mcp.sakneen.com for AI assistants such as Claude.
image: https://www.sakneen.com/og/
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sakneen.com requiring OAuth; 13 tools listed.
  name: Sakneen MCP connector
  slug: sakneen-mcp-connector
modified: '2026-12-23'
name: Sakneen
nav: Providers
network: true
overview: 'Sakneen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Compounds API, Health API, Leads API, and 3 more. Tagged areas include Company, Real Estate, PropTech, Property Developers, and Brokerages.


  The Sakneen catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sakneen''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 45 more developer resources.'
plans:
- name: Sakneen Plans Pricing
  plan_count: 3
  slug: sakneen-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Sakneen Rate Limits
  slug: sakneen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Sakneen API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 7
  slug: sakneen-rules
scopes:
- name: Sakneen Scopes
  scope_count: 2
  slug: sakneen-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.7
      facet: regulatory
      mean: 20.6
      score: 58.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 58.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 56.5
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 58.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Sakneen Authentication
  slug: sakneen-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Sakneen Domain Security
  slug: sakneen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 3
skills:
- name: capture-website-lead
  slug: sakneen-capture-website-lead
  url: https://artifacts.apis.io/sakneen/skills/sakneen-capture-website-lead.md
- name: sync-reservation
  slug: sakneen-sync-reservation
  url: https://artifacts.apis.io/sakneen/skills/sakneen-sync-reservation.md
- name: sync-unit-inventory
  slug: sakneen-sync-unit-inventory
  url: https://artifacts.apis.io/sakneen/skills/sakneen-sync-unit-inventory.md
slug: sakneen
tags:
- Company
- Real Estate
- PropTech
- Property Developers
- Brokerages
- Inventory
- Leads
- Reservations
- Webhook
- MCP
website: https://www.sakneen.com/
---
