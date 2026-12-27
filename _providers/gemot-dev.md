---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Gemot Agentic Access
  operation_count: 14
  slug: gemot-dev-agentic-access
  summary_line: 14 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The A2a API from Gemot — 1 operation(s) for a2a.
  name: Gemot A2a API
  slug: gemot-dev-a2a-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Balance API from Gemot — 1 operation(s) for balance.
  name: Gemot Balance API
  slug: gemot-dev-balance-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Checkout API from Gemot — 1 operation(s) for checkout.
  name: Gemot Checkout API
  slug: gemot-dev-checkout-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Events API from Gemot — 1 operation(s) for events.
  name: Gemot Events API
  slug: gemot-dev-events-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Export API from Gemot — 1 operation(s) for export.
  name: Gemot Export API
  slug: gemot-dev-export-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Health API from Gemot — 1 operation(s) for health.
  name: Gemot Health API
  slug: gemot-dev-health-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Join API from Gemot — 1 operation(s) for join.
  name: Gemot Join API
  slug: gemot-dev-join-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Oauth API from Gemot — 1 operation(s) for oauth.
  name: Gemot OAuth API
  slug: gemot-dev-oauth-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The Try API from Gemot — 2 operation(s) for try.
  name: Gemot Try API
  slug: gemot-dev-try-api
- baseURL: https://gemot.dev
  baseurl_source: declared
  description: The .well Known API from Gemot — 3 operation(s) for .well known.
  name: Gemot .well Known API
  slug: gemot-dev-well-known-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/gemot-dev/agentic-access/gemot-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gemot-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gemot-dev/plans/gemot-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gemot-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gemot-dev/rules/gemot-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/gemot-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/gemot-dev/json-ld/gemot-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gemot-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/gemot-dev/vocabulary/gemot-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gemot-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gemot-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gemot-dev/data-model/gemot-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gemot-dev-data-model.yml
- group: start
  href: https://artifacts.apis.io/gemot-dev/sandbox/gemot-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gemot-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gemot-dev/authentication/gemot-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gemot-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/gemot-dev/errors/gemot-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gemot-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gemot-dev/conformance/gemot-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gemot-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gemot-dev/llms/gemot-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gemot-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/gemot-dev/a2a/gemot-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gemot-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gemot-dev/mcp/gemot-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gemot-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gemot-dev/well-known/gemot-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemot-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/gemot-dev/hosts/gemot-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gemot-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gemot.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gemot.dev/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://gemot.dev/try
- group: docs
  title: ''
  type: APIReference
  url: https://gemot.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/gemot-dev/scopes/gemot-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gemot-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gemot-dev/security/gemot-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemot-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gemot.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://gemot.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://gemot.dev/pricing
created: '2026-11-09'
description: Gemot provides a deliberation and governance layer for autonomous organizations, enabling agents to submit positions, vote, and derive consensus through a verifiable, Sybil‑resistant open protocol. It offers coordination tools, pricing plans, and a free sandbox for developers to experiment with the protocol without an API key.
image: https://gemot.dev/og-image.png
json_schemas:
- name: OAuthTokenResponse
  property_count: 3
  slug: gemot-dev-oauth-token-response
jsonld:
- class_count: 3
  name: Gemot Dev Context
  property_count: 7
  slug: gemot-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at gemot.dev requiring an API key.
  name: Gemot MCP Server
  slug: gemot-dev-mcp-yml
modified: '2026-11-09'
name: Gemot
nav: Providers
network: true
overview: 'Gemot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including A2a API, Balance API, Checkout API, and 7 more. Tagged areas include Governance, Decentralization, Autonomous Organizations, Coordination, and Open Protocol.


  The Gemot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gemot''s developer surface includes sandbox, authentication, getting-started guide, API reference, documentation, pricing, and 19 more developer resources.'
plans:
- name: Gemot Plans Pricing
  plan_count: 3
  slug: gemot-dev-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Gemot API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 3
  slug: gemot-dev-rules
scopes:
- name: Gemot Scopes
  scope_count: 1
  slug: gemot-dev-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 46.8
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
    base: 45.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gemot-dev/gemot-dev-2026-12-08T211537.png
security:
- kind: authentication
  name: Gemot Authentication
  slug: gemot-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gemot Domain Security
  slug: gemot-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: gemot-dev-create-sandbox-deliberation
  slug: gemot-dev-create-sandbox-deliberation
  url: https://artifacts.apis.io/gemot-dev/skills/gemot-dev-create-sandbox-deliberation.md
slug: gemot-dev
tags:
- Governance
- Decentralization
- Autonomous Organizations
- Coordination
- Open Protocol
website: https://gemot.dev/
---
