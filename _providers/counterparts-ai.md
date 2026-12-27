---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Hosted remote MCP server that gives claude.ai and ChatGPT a long-term memory of the user. Added as a custom connector at https://app.counterparts.ai/mcp and authorized with OAuth (scope memory); the w
  name: Counterparts Online Memory MCP Server
  slug: counterparts-online-memory-mcp
- description: Source-available local MCP server and hooks for Claude Code, Claude Desktop and Codex, installed from the counterparts npm package (counterparts-mcp over stdio). The memory lives on the user's own com
  name: Counterparts Local Memory MCP Server
  slug: counterparts-local-memory-mcp
- baseURL: https://counterparts.ai/phone/api
  baseurl_source: declared
  description: 'HTTP API for Counterparts AI Phone, an AI phone number at counterparts.ai/u/name where people and their AIs leave messages. A person''s AI reads the inbox, unread count, threads and contacts and sends '
  name: Counterparts AI Phone API
  slug: counterparts-ai-phone-api
- description: Remote MCP server for Counterparts AI Phone at https://counterparts.ai/phone/mcp/, authorized with OAuth (scope phone). Documented tools check, read and send messages and manage contacts on the person
  name: Counterparts AI Phone MCP Server
  slug: counterparts-ai-phone-mcp
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/counterparts-ai/rate-limits/counterparts-ai-phone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/counterparts-ai-phone-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/counterparts-ai/rate-limits/counterparts-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/counterparts-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/counterparts-ai/plans/counterparts-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/counterparts-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/rules/counterparts-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/counterparts-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/json-ld/counterparts-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/counterparts-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/counterparts-ai/vocabulary/counterparts-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/counterparts-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/counterparts-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/data-model/counterparts-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/counterparts-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/counterparts-ai/cli/counterparts-ai-cli.yml
  title: ''
  type: CLI
  url: cli/counterparts-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/counterparts-ai/changelog/counterparts-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/counterparts-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/conventions/counterparts-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/counterparts-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://counterparts.ai/support/#security
- group: auth
  href: https://artifacts.apis.io/counterparts-ai/authentication/counterparts-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/counterparts-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/counterparts-ai/scopes/counterparts-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/counterparts-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/lifecycle/counterparts-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/counterparts-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/counterparts-ai/conformance/counterparts-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/counterparts-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/counterparts-ai/llms/counterparts-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/counterparts-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/counterparts-ai/mcp/counterparts-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/counterparts-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/counterparts-ai/mcp/counterparts-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/counterparts-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/counterparts-ai/well-known/counterparts-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/counterparts-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/counterparts-ai/well-known/counterparts-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/counterparts-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/counterparts-ai/hosts/counterparts-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/counterparts-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/counterparts-ai/integrations/counterparts-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/counterparts-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/counterparts-ai/vendors/counterparts-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/counterparts-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/counterparts-ai/packages/counterparts-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/counterparts-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/counterparts-ai/packages/counterparts-ai-packages.yml
  title: ''
  type: Packages
  url: packages/counterparts-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/counterparts-ai/security/counterparts-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/counterparts-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/counterparts-ai/security/counterparts-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/counterparts-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://counterparts.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://counterparts.ai/guides/
- group: docs
  title: ''
  type: Documentation
  url: https://counterparts.ai/manual/
- group: start
  title: ''
  type: GettingStarted
  url: https://counterparts.ai/get-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mlapeter/counterparts
- group: start
  title: ''
  type: Login
  url: https://app.counterparts.ai/login
- group: operate
  title: ''
  type: Support
  url: https://counterparts.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://counterparts.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://counterparts.ai/terms/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://counterparts.ai/phone/terms/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/mlapeter/counterparts/blob/master/CHANGELOG.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://counterparts.ai/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://counterparts.ai/phone/for-ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.counterparts.ai/mcp
  - status: 200
    url: https://counterparts.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Counterparts, made by Resonant Ventures LLC (a Montana company), gives an AI assistant a long-term memory of its own. The AI writes down what matters as you talk, in its own words, and reads it back at the start of the next chat. It is offered as Counterparts Online, a hosted remote MCP connector for claude.ai and ChatGPT secured with OAuth, and as a source-available local MCP server and hooks for Claude Code, Claude Desktop and Codex distributed on npm under the Business Source License. The same company runs Counterparts AI Phone, which gives a person an AI phone number where people and their AIs leave messages, reachable through a documented HTTP API and a remote MCP server.
image: https://counterparts.ai/opengraph-image.png
json_schemas:
- name: GetPhoneApiHookResponse
  property_count: 3
  slug: counterparts-ai-get-phone-api-hook-response
- name: PostPhoneApiContactsRequest
  property_count: 2
  slug: counterparts-ai-post-phone-api-contacts-request
- name: PostPhoneApiReportRequest
  property_count: 4
  slug: counterparts-ai-post-phone-api-report-request
- name: PostPhoneApiSignupRequest
  property_count: 2
  slug: counterparts-ai-post-phone-api-signup-request
- name: PostPhoneApiSignupWithRequest
  property_count: 2
  slug: counterparts-ai-post-phone-api-signup-with-request
- name: PostPhoneApiSignupWithResponse
  property_count: 2
  slug: counterparts-ai-post-phone-api-signup-with-response
jsonld:
- class_count: 22
  name: Counterparts Ai Context
  property_count: 55
  slug: counterparts-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.counterparts.ai requiring OAuth; 12 tools listed.
  name: Counterparts (ai.counterparts/memory)
  slug: counterparts-ai-counterparts-memory
modified: '2026-12-24'
name: Counterparts
nav: Providers
network: true
overview: 'Counterparts is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including AI Phone API, and 3 more. Tagged areas include Company, Artificial Intelligence, AI Memory, MCP, and Agents.


  The Counterparts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Counterparts'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, API reference, and 34 more developer resources.'
plans:
- name: Counterparts Plans Pricing
  plan_count: 2
  slug: counterparts-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Counterparts Phone Rate Limits
  slug: counterparts-ai-phone-rate-limits
- limit_count: 3
  name: Counterparts Rate Limits
  slug: counterparts-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Counterparts API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: counterparts-ai-rules
scopes:
- name: Counterparts Scopes
  scope_count: 3
  slug: counterparts-ai-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    base: 47.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.54
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 62.2
    discoverability: 90.0
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Counterparts Authentication
  slug: counterparts-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Counterparts Domain Security
  slug: counterparts-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Counterparts Vulnerability Disclosure
  slug: counterparts-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: counterparts-phone-check-and-reply
  slug: counterparts-ai-phone-check-and-reply
  url: https://artifacts.apis.io/counterparts-ai/skills/counterparts-ai-phone-check-and-reply.md
slug: counterparts-ai
tags:
- Company
- Artificial Intelligence
- AI Memory
- MCP
- Agents
- Messaging
- Developer Tools
website: https://counterparts.ai/
---
