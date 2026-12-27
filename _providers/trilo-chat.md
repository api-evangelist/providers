---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Trilo provides an AI‑powered workspace with collaborative features; public documentation exists but no machine‑readable API contract was found.
  name: Trilo API
  slug: trilo-api
artifact_total: 10
asyncapis:
- description: ''
  name: Trilo Chat Webhooks
  slug: trilo-chat-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/trilo-chat/plans/trilo-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trilo-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/rules/trilo-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/trilo-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/json-ld/trilo-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trilo-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/trilo-chat/vocabulary/trilo-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trilo-chat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/asyncapi/trilo-chat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trilo-chat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/data-model/trilo-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trilo-chat-data-model.yml
- group: build
  href: https://artifacts.apis.io/trilo-chat/cli/trilo-chat-cli.yml
  title: ''
  type: CLI
  url: cli/trilo-chat-cli.yml
- group: operate
  href: https://artifacts.apis.io/trilo-chat/changelog/trilo-chat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trilo-chat-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trilo-chat/authentication/trilo-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trilo-chat-authentication.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/errors/trilo-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trilo-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trilo-chat/conformance/trilo-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trilo-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trilo-chat/llms/trilo-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trilo-chat-llms.txt
- group: other
  href: https://artifacts.apis.io/trilo-chat/a2a/trilo-chat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trilo-chat-a2a.yml
- group: agent
  href: https://artifacts.apis.io/trilo-chat/mcp/trilo-chat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trilo-chat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trilo-chat/well-known/trilo-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trilo-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/trilo-chat/hosts/trilo-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trilo-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/trilo-chat/vendors/trilo-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trilo-chat-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trilohq
- group: operate
  title: ''
  type: ChangeLog
  url: https://trilo.chat/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trilo.chat/developers/cli/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trilo.chat/llms.txt
- group: auth
  href: https://artifacts.apis.io/trilo-chat/security/trilo-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trilo-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trilo.chat/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trilo.chat/
- group: operate
  title: ''
  type: Support
  url: https://trilo.chat/support
- group: company
  title: ''
  type: Blog
  url: https://trilo.chat/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trilo.chat/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trilo.chat/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trilo.chat/privacy
- group: commercial
  href: https://artifacts.apis.io/trilo-chat/terms/trilo-chat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trilo-chat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trilo-chat/privacy/trilo-chat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trilo-chat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trilo-chat/eligibility/trilo-chat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trilo-chat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trilo-chat/ai-preferences/trilo-chat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trilo-chat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trilo-chat/data-license/trilo-chat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trilo-chat-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.trilo.chat/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.trilo.chat/.well-known/skills/index.json
coverage:
  checked: '2026-10-31'
  detail: The public documentation is readable but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://docs.trilo.chat/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Trilo is an AI‑powered workspace that unifies chat, tasks, documents, calendar, and social media scheduling into a single collaborative platform. Its autonomous AI coworkers operate 24/7, handling meetings, knowledge management, and workflow automation, eliminating tool sprawl and boosting team productivity. The service is delivered via web and native apps for macOS, iOS, Android, and integrates with popular tools through MCP.
finops:
- has_sources: true
  method: derived
  name: trilo-chat Finops
  primary_unit: subscription
  service_category: ''
  slug: trilo-chat-finops
  template: false
image: https://trilo.chat/logo_black0.png
jsonld:
- class_count: 2
  name: Trilo Chat Context
  property_count: 4
  slug: trilo-chat-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.trilo.chat.
  name: trilo-chat MCP Server
  slug: trilo-chat-mcp-yml
modified: '2026-10-31'
name: trilo-chat
nav: Providers
network: true
overview: 'trilo-chat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Productivity, Workspace, and Chatbots.


  The trilo-chat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  trilo-chat''s developer surface includes CLI, changelog, authentication, getting-started guide, API reference, documentation, support, and 29 more developer resources.'
plans:
- name: trilo-chat Plans Pricing
  plan_count: 3
  slug: trilo-chat-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: trilo-chat Rate Limits
  slug: trilo-chat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: trilo-chat API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: trilo-chat-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.51
  coverage:
    artifact_dirs: 41
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 45.5
    developer_ergonomics: 62.1
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trilo-chat/trilo-chat-2026-11-03T145259.png
security:
- kind: authentication
  name: trilo-chat Authentication
  slug: trilo-chat-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: trilo-chat Domain Security
  slug: trilo-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trilo-chat
tags:
- Artificial Intelligence
- Collaboration
- Productivity
- Workspace
- Chatbots
website: https://trilo.chat/
---
