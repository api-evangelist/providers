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
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.getassistant.io
  baseurl_source: declared
  description: Plain HTTPS and JSON API for reading and writing everything Assistant adds to Basecamp from scripts and integrations - custom field values (including the built-in Status and Tags fields), field and op
  name: Assistant for Basecamp API
  slug: assistant-for-basecamp-api
- description: Remote Streamable HTTP MCP server that exposes Assistant's routes as assistant_-prefixed tools so any MCP client can read and set custom field values, statuses and tags, manage fields and options, per
  name: Assistant for Basecamp MCP Server
  slug: assistant-for-basecamp-mcp-server
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/getassistant-io/rate-limits/getassistant-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getassistant-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getassistant-io/plans/getassistant-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getassistant-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/rules/getassistant-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getassistant-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/json-ld/getassistant-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getassistant-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/getassistant-io/vocabulary/getassistant-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getassistant-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getassistant-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/data-model/getassistant-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getassistant-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getassistant-io/changelog/getassistant-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getassistant-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/conventions/getassistant-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getassistant-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getassistant-io/authentication/getassistant-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getassistant-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getassistant-io/scopes/getassistant-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getassistant-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/lifecycle/getassistant-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getassistant-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/errors/getassistant-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/getassistant-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/getassistant-io/conformance/getassistant-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getassistant-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getassistant-io/llms/getassistant-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getassistant-io-llms.txt
- group: build
  href: https://artifacts.apis.io/getassistant-io/mcp/getassistant-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getassistant-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getassistant-io/mcp/getassistant-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getassistant-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getassistant-io/well-known/getassistant-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getassistant-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getassistant-io/hosts/getassistant-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getassistant-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getassistant-io/integrations/getassistant-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getassistant-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getassistant-io/vendors/getassistant-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getassistant-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getassistant-io/security/getassistant-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getassistant-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getassistant.io/
- group: docs
  title: ''
  type: APIReference
  url: https://getassistant.io/api/
- group: docs
  title: ''
  type: Documentation
  url: https://getassistant.io/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://getassistant.io/help/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://getassistant.io/help/
- group: operate
  title: ''
  type: Contact
  url: https://getassistant.io/contact/
- group: company
  title: ''
  type: About
  url: https://getassistant.io/about/
- group: company
  title: ''
  type: Blog
  url: https://getassistant.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://getassistant.io/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://getassistant.io/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://getassistant.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getassistant.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getassistant.io/terms/
- group: start
  title: ''
  type: Login
  url: https://app.getassistant.io/login
- group: other
  title: ''
  type: Subprocessors
  url: https://getassistant.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getassistant.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.getassistant.io/mcp
  - status: 200
    url: https://getassistant.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Assistant for Basecamp is a small, self-funded company whose browser extension for Chrome and Firefox adds Kanban boards, tags, statuses, custom fields, automations, WIP limits, voice note transcription and a Docs & Files grid inline on Basecamp 3, 4 and 5. Alongside the extension it publishes a token-authenticated REST API at api.getassistant.io for reading and writing the records it stores next to Basecamp data (field values, field and option setup, per-project field settings, saved Kanban views, automation rules and WIP limits), and a remote Streamable HTTP MCP server with OAuth 2.1 sign-in that exposes the same routes as tools for Claude, ChatGPT, Codex, Cursor and other MCP clients. Projects, to-dos, cards and people stay on Basecamp's own API. It is not affiliated with 37signals or Basecamp.
image: https://getassistant.io/images/og-home.png
json_schemas:
- name: PostAutomationsRequest
  property_count: 6
  slug: getassistant-io-post-automations-request
- name: PostCustomFieldsAttachOptionRequest
  property_count: 4
  slug: getassistant-io-post-custom-fields-attach-option-request
- name: PostCustomFieldsDetachOptionRequest
  property_count: 4
  slug: getassistant-io-post-custom-fields-detach-option-request
- name: PostCustomFieldsRequest
  property_count: 4
  slug: getassistant-io-post-custom-fields-request
- name: PostCustomFieldsSetValueRequest
  property_count: 5
  slug: getassistant-io-post-custom-fields-set-value-request
- name: PutCustomFieldsFieldidRequest
  property_count: 3
  slug: getassistant-io-put-custom-fields-fieldid-request
jsonld:
- class_count: 31
  name: Getassistant Io Context
  property_count: 26
  slug: getassistant-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.getassistant.io over streamable HTTP requiring OAuth; 29 tools listed.
  name: Assistant for Basecamp MCP server
  slug: io-getassistant-assistant-for-basecamp
modified: '2026-12-25'
name: Assistant for Basecamp
nav: Providers
network: true
overview: 'Assistant for Basecamp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Basecamp, Project Management, Browser Extension, Kanban, and Custom Fields.


  The Assistant for Basecamp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Assistant for Basecamp''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Assistant for Basecamp Plans Pricing
  plan_count: 3
  slug: getassistant-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Assistant for Basecamp Rate Limits
  slug: getassistant-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Assistant for Basecamp API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: getassistant-io-rules
scopes:
- name: Assistant for Basecamp Scopes
  scope_count: 2
  slug: getassistant-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    base: 45.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Assistant for Basecamp Authentication
  slug: getassistant-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Assistant for Basecamp Domain Security
  slug: getassistant-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: getassistant-io-create-automation-rule
  slug: getassistant-io-create-automation-rule
  url: https://artifacts.apis.io/getassistant-io/skills/getassistant-io-create-automation-rule.md
- name: assistant-for-basecamp
  slug: getassistant-io-provider-skill
  url: https://artifacts.apis.io/getassistant-io/skills/getassistant-io-provider-skill.md
- name: getassistant-io-set-status-on-basecamp-items
  slug: getassistant-io-set-status-on-basecamp-items
  url: https://artifacts.apis.io/getassistant-io/skills/getassistant-io-set-status-on-basecamp-items.md
slug: getassistant-io
tags:
- Basecamp
- Project Management
- Browser Extension
- Kanban
- Custom Fields
- Automation
- MCP
- Productivity
website: https://getassistant.io/
---
