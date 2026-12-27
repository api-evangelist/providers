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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PlanWire Agentic Access
  operation_count: 15
  slug: planwire-io-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 1
apis:
- description: 'PlanWire MCP server, documented on planwire.io/mcp as a local stdio server installed with `npx -y planwire-mcp` (npm package planwire-mcp, source github.com/beshogun/planwire-mcp) and configured with '
  name: PlanWire MCP Server
  slug: planwire-mcp-server
- baseURL: https://api.planwire.io
  baseurl_source: declared
  description: The Account API from PlanWire, for account.
  name: PlanWire Account API
  slug: planwire-io-account-api
- baseURL: https://api.planwire.io
  baseurl_source: declared
  description: Search and retrieve planning applications
  name: PlanWire Applications API
  slug: planwire-io-applications-api
- baseURL: https://api.planwire.io
  baseurl_source: declared
  description: Browse available local authorities
  name: PlanWire Councils API
  slug: planwire-io-councils-api
- baseURL: https://api.planwire.io
  baseurl_source: declared
  description: Health and status endpoints
  name: PlanWire System API
  slug: planwire-io-system-api
- baseURL: https://api.planwire.io
  baseurl_source: declared
  description: Real-time delivery when new applications match your filter
  name: PlanWire Webhooks API
  slug: planwire-io-webhooks-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/planwire-io/agentic-access/planwire-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planwire-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/planwire-io/rate-limits/planwire-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planwire-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/planwire-io/plans/planwire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planwire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/rules/planwire-io-rules.yml
  title: ''
  type: Spectral
  url: rules/planwire-io-rules.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/json-ld/planwire-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planwire-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/planwire-io/vocabulary/planwire-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planwire-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/planwire-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/data-model/planwire-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planwire-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/conventions/planwire-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/planwire-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/conventions/planwire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planwire-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/planwire-io/security/planwire-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/planwire-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/lifecycle/planwire-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planwire-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/errors/planwire-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planwire-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planwire-io/conformance/planwire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planwire-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/planwire-io/overlays/planwire-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/planwire-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/planwire-io/mcp/planwire-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/planwire-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/planwire-io/mcp/planwire-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/planwire-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/planwire-io/well-known/planwire-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/planwire-io-security.txt
- group: auth
  href: https://artifacts.apis.io/planwire-io/well-known/planwire-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/planwire-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/planwire-io/well-known/planwire-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planwire-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/planwire-io/hosts/planwire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/planwire-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/planwire-io/vendors/planwire-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/planwire-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/planwire-io/packages/planwire-io-packages.yml
  title: ''
  type: SDKs
  url: packages/planwire-io-packages.yml
- group: build
  href: https://artifacts.apis.io/planwire-io/packages/planwire-io-packages.yml
  title: ''
  type: Packages
  url: packages/planwire-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/planwire-io/authentication/planwire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planwire-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://planwire.io/
- group: docs
  title: ''
  type: Documentation
  url: https://planwire.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://planwire.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://planwire.io/#signup
- group: company
  title: ''
  type: Blog
  url: https://planwire.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://planwire.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planwire.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planwire.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/bennroyys-team/planwire-uk-planning-api/collection/e8nwkju/planwire-uk-planning-api
- group: auth
  href: https://artifacts.apis.io/planwire-io/security/planwire-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/planwire-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/planwire-io/security/planwire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planwire-io-domain-security.yml
created: '2026-12-25'
description: PlanWire is a monitored UK planning applications API and planning-led property intelligence service, operated by Orra Designs Ltd, a company registered in Scotland. It aggregates planning applications and decisions from UK local planning authorities, offering postcode and nearby search, council and reference lookups, source links back to council records, property flags, market evidence, portfolio screening, signed change-delivery webhooks and an MCP server, so developers can build planning data into proptech, CRM, due-diligence and lead-generation products without maintaining council-source integrations.
image: https://planwire.io/og-planwire.png
json_schemas:
- name: ApplicationIntelligenceSignal
  property_count: 2
  slug: planwire-io-application-intelligence-signal
- name: ApplicationRefreshAccepted
  property_count: 1
  slug: planwire-io-application-refresh-accepted
- name: Application
  property_count: 46
  slug: planwire-io-application
- name: Council
  property_count: 11
  slug: planwire-io-council
- name: Meta
  property_count: 10
  slug: planwire-io-meta
- name: Webhook
  property_count: 6
  slug: planwire-io-webhook
jsonld:
- class_count: 12
  name: Planwire Io Context
  property_count: 96
  slug: planwire-io-context
layout: provider
mcp_servers:
- description: Official open-source MCP server for PlanWire (UK planning application data). It runs on your own machine over stdio, is published on npm as `planwire-mcp`, and is a thin wrapper over the public PlanWi
  name: PlanWire MCP Server
  slug: planwire-mcp-server
modified: '2026-12-25'
name: PlanWire
nav: Providers
network: true
overview: 'PlanWire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Applications API, Councils API, and 3 more. Tagged areas include Company, Planning Data, Property Data, PropTech, and United Kingdom.


  The PlanWire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlanWire''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 31 more developer resources.'
plans:
- name: PlanWire Plans Pricing
  plan_count: 5
  slug: planwire-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 7
  name: PlanWire Rate Limits
  slug: planwire-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PlanWire API Rules
  rule_count: 64
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 9
  slug: planwire-io-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 36.6
    discoverability: 66.7
    operational_transparency: 52.4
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
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PlanWire Authentication
  slug: planwire-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PlanWire Domain Security
  slug: planwire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PlanWire Vulnerability Disclosure
  slug: planwire-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: planwire-monitor-with-webhooks
  slug: planwire-io-monitor-with-webhooks
  url: https://artifacts.apis.io/planwire-io/skills/planwire-io-monitor-with-webhooks.md
- name: planwire-refresh-applications
  slug: planwire-io-refresh-applications
  url: https://artifacts.apis.io/planwire-io/skills/planwire-io-refresh-applications.md
- name: planwire-search-planning-applications
  slug: planwire-io-search-planning-applications
  url: https://artifacts.apis.io/planwire-io/skills/planwire-io-search-planning-applications.md
slug: planwire-io
tags:
- Company
- Planning Data
- Property Data
- PropTech
- United Kingdom
- Local Government
- Webhook
- Real Estate
website: https://planwire.io/
---
