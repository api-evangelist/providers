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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: DemoPage Agentic Access
  operation_count: 14
  slug: demopage-io-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Account API from DemoPage, for account.
  name: DemoPage Account API
  slug: demopage-io-account-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Connections API from DemoPage, for connections.
  name: DemoPage Connections API
  slug: demopage-io-connections-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The D API from DemoPage, for d.
  name: DemoPage D API
  slug: demopage-io-d-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Demos API from DemoPage, for demos.
  name: DemoPage Demos API
  slug: demopage-io-demos-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Events API from DemoPage, for events.
  name: DemoPage Events API
  slug: demopage-io-events-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Leads API from DemoPage, for leads.
  name: DemoPage Leads API
  slug: demopage-io-leads-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Mcp API from DemoPage, for mcp.
  name: DemoPage MCP API
  slug: demopage-io-mcp-api
- baseURL: https://app.demopage.io
  baseurl_source: declared
  description: The Members API from DemoPage, for members.
  name: DemoPage Members API
  slug: demopage-io-members-api
artifact_total: 24
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://app.demopage.io/mcp
- group: agent
  href: https://artifacts.apis.io/demopage-io/agentic-access/demopage-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demopage-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/demopage-io/rate-limits/demopage-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/demopage-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/demopage-io/plans/demopage-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demopage-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/rules/demopage-io-rules.yml
  title: ''
  type: Spectral
  url: rules/demopage-io-rules.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/json-ld/demopage-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/demopage-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/demopage-io/vocabulary/demopage-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/demopage-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/demopage-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/data-model/demopage-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demopage-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/components/demopage-io-components.yml
  title: ''
  type: Components
  url: components/demopage-io-components.yml
- group: build
  href: https://artifacts.apis.io/demopage-io/cli/demopage-io-cli.yml
  title: ''
  type: CLI
  url: cli/demopage-io-cli.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/conventions/demopage-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/demopage-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/conventions/demopage-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demopage-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/demopage-io/scopes/demopage-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demopage-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/lifecycle/demopage-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demopage-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/errors/demopage-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/demopage-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/errors/demopage-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demopage-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/demopage-io/conformance/demopage-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demopage-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/demopage-io/overlays/demopage-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/demopage-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/demopage-io/llms/demopage-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demopage-io-llms.txt
- group: other
  href: https://artifacts.apis.io/demopage-io/a2a/demopage-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/demopage-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/demopage-io/mcp/demopage-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/demopage-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/demopage-io/well-known/demopage-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/demopage-io-security.txt
- group: auth
  href: https://artifacts.apis.io/demopage-io/well-known/demopage-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/demopage-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/demopage-io/well-known/demopage-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demopage-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/demopage-io/hosts/demopage-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/demopage-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/demopage-io/integrations/demopage-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/demopage-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/demopage-io/packages/demopage-io-packages.yml
  title: ''
  type: SDKs
  url: packages/demopage-io-packages.yml
- group: build
  href: https://artifacts.apis.io/demopage-io/packages/demopage-io-packages.yml
  title: ''
  type: Packages
  url: packages/demopage-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/demopage-io/authentication/demopage-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demopage-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/demopage-io/security/demopage-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/demopage-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/demopage-io/security/demopage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demopage-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://demopage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://demopage.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://demopage.io/help/get-started
- group: operate
  title: ''
  type: Support
  url: https://demopage.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://demopage.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://demopage.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://demopage.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://demopage.io/security
- group: operate
  title: ''
  type: Contact
  url: https://demopage.io/early-access
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCfQ2VJGPumdAyTnaCdUoEug
- group: agent
  title: ''
  type: LLMsTxt
  url: https://demopage.io/llms.txt
created: '2026-12-24'
description: DemoPage is an AI demo agent for software companies and any team whose product, portal or how-to runs in a web browser. Visitors say what they want to see and DemoPage shows them the vendor's real product live in a secure browser it runs, explaining each screen, answering questions only from vendor-selected pages in 17 languages, and sending the lead plus a shareable recap to the vendor's team. It also records tailored pre-call demos for new leads, and publishes an OpenAPI-described REST API, MCP servers, an npm embed package and agent-oriented llms.txt documentation.
image: https://demopage.io/tools/og/home
json_schemas:
- name: CrmLead
  property_count: 23
  slug: demopage-io-crm-lead
jsonld:
- class_count: 1
  name: Demopage Io Context
  property_count: 23
  slug: demopage-io-context
layout: provider
mcp_servers:
- description: ''
  name: DemoPage MCP Server
  slug: mcp
modified: '2026-12-24'
name: DemoPage
nav: Providers
network: true
overview: 'DemoPage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Connections API, D API, and 5 more. Tagged areas include Company, AI Agents, Product Demos, Sales, and Lead Generation.


  The DemoPage catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DemoPage''s developer surface includes CLI, authentication, documentation, getting-started guide, support, pricing, YouTube channel, and 36 more developer resources.'
plans:
- name: DemoPage Plans Pricing
  plan_count: 6
  slug: demopage-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: DemoPage Rate Limits
  slug: demopage-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: DemoPage API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: demopage-io-rules
scopes:
- name: DemoPage Scopes
  scope_count: 1
  slug: demopage-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.22
  coverage:
    artifact_dirs: 30
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 57.4
    developer_ergonomics: 60.5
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
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DemoPage Authentication
  slug: demopage-io-authentication
  summary_line: http/oauth2 · 6 schemes
- kind: domain-security
  name: DemoPage Domain Security
  slug: demopage-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DemoPage Vulnerability Disclosure
  slug: demopage-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: create-demopage
  slug: demopage-io-create-demopage
  url: https://artifacts.apis.io/demopage-io/skills/demopage-io-create-demopage.md
- name: demopage-embed
  slug: demopage-io-demopage-embed
  url: https://artifacts.apis.io/demopage-io/skills/demopage-io-demopage-embed.md
- name: demopage-leads-to-crm
  slug: demopage-io-demopage-leads-to-crm
  url: https://artifacts.apis.io/demopage-io/skills/demopage-io-demopage-leads-to-crm.md
- name: demopage-results
  slug: demopage-io-demopage-results
  url: https://artifacts.apis.io/demopage-io/skills/demopage-io-demopage-results.md
- name: demopage-website-audit
  slug: demopage-io-demopage-website-audit
  url: https://artifacts.apis.io/demopage-io/skills/demopage-io-demopage-website-audit.md
slug: demopage-io
tags:
- Company
- AI Agents
- Product Demos
- Sales
- Lead Generation
- Software-as-a-Service
- MCP
website: https://demopage.io/
---
