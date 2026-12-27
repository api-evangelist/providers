---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Parahelp Agentic Access
  operation_count: 6
  slug: parahelp-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) with OAuth sign-in, or an API key for agents that cannot sign in through a browser, that lets internal agents such as Claude, ChatGPT, Cursor or Codex join a Parahe
  name: Parahelp MCP Server
  slug: parahelp-mcp-server
- baseURL: https://external-api.parahelp.com
  baseurl_source: declared
  description: The Support API API from Parahelp, for support api.
  name: Parahelp Support API
  slug: parahelp-support-api-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/parahelp/agentic-access/parahelp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parahelp-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parahelp/plans/parahelp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parahelp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parahelp/rules/parahelp-rules.yml
  title: ''
  type: Spectral
  url: rules/parahelp-rules.yml
- group: design
  href: https://artifacts.apis.io/parahelp/json-ld/parahelp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parahelp-context.jsonld
- group: design
  href: https://artifacts.apis.io/parahelp/vocabulary/parahelp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parahelp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parahelp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parahelp/data-model/parahelp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parahelp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/parahelp/changelog/parahelp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parahelp-changelog.yml
- group: design
  href: https://artifacts.apis.io/parahelp/conventions/parahelp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/parahelp-conventions.yml
- group: design
  href: https://artifacts.apis.io/parahelp/conventions/parahelp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parahelp-conventions.yml
- group: design
  href: https://artifacts.apis.io/parahelp/lifecycle/parahelp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parahelp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parahelp/errors/parahelp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parahelp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parahelp/conformance/parahelp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parahelp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parahelp/llms/parahelp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parahelp-llms.txt
- group: build
  href: https://artifacts.apis.io/parahelp/mcp/parahelp-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parahelp-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parahelp/mcp/parahelp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parahelp-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parahelp/well-known/parahelp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parahelp-well-known.yml
- group: other
  href: https://artifacts.apis.io/parahelp/hosts/parahelp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parahelp-hosts.yml
- group: build
  href: https://artifacts.apis.io/parahelp/integrations/parahelp-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parahelp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parahelp/vendors/parahelp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parahelp-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://parahelp.com/security
- group: auth
  href: https://artifacts.apis.io/parahelp/authentication/parahelp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parahelp-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parahelp/security/parahelp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parahelp-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parahelp/security/parahelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parahelp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parahelp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://parahelp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://parahelp.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://parahelp.com/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://parahelp.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://parahelp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://parahelp.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parahelp.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parahelp.com/legal/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://app.parahelp.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parahelp-ai
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/parahelp_ai
- group: operate
  title: ''
  type: FAQ
  url: https://parahelp.com/docs/faq
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://parahelp.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://parahelp.com/legal/privacy-policy
created: '2026-12-23'
description: Parahelp (operated by Copilot Labs, Inc., a Y Combinator-backed company) is a support system for AI-native teams. Customer agents resolve tickets in a company's support channels (Intercom, Zendesk, Front, Plain, Pylon, email, Slack, live chat), and when they lack context or permissions Parahelp requests it from the team and from internal agents such as Claude, Cursor or Codex, then releases what they provide as configurations. Developers integrate through the Parahelp Support API, which lets a custom channel send events into sessions and read customer-agent replies back, and through a remote MCP server with OAuth sign-in that lets internal agents work in a Parahelp workspace.
image: https://framerusercontent.com/images/XT88xcwKl22lkr6DNskoIKRXeo.jpeg
json_schemas:
- name: SupportApiSessionListResponse
  property_count: 2
  slug: parahelp-support-api-session-list-response
- name: SupportDataEventCreateRequest
  property_count: 3
  slug: parahelp-support-data-event-create-request
- name: SupportEmailReplyRequest
  property_count: 5
  slug: parahelp-support-email-reply-request
- name: SupportEventCreateResponse
  property_count: 4
  slug: parahelp-support-event-create-response
- name: SupportEventListResponse
  property_count: 2
  slug: parahelp-support-event-list-response
- name: SupportSessionUpdatedEventCreateRequest
  property_count: 4
  slug: parahelp-support-session-updated-event-create-request
jsonld:
- class_count: 19
  name: Parahelp Context
  property_count: 33
  slug: parahelp-context
layout: provider
mcp_servers:
- description: Parahelp’s MCP server lets internal agents (Claude, ChatGPT, Cursor, Codex, Devin, VS Code or a custom agent) work in a Parahelp workspace as users with their own name, role and inbox.
  name: Parahelp MCP Server
  slug: parahelp-mcp-server
modified: '2026-12-23'
name: Parahelp
nav: Providers
network: true
overview: 'Parahelp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Support API, and 1 more. Tagged areas include Company, Customer Service, AI Agents, Help Desk, and Ticketing.


  The Parahelp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parahelp''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Parahelp Plans Pricing
  plan_count: 3
  slug: parahelp-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Parahelp Rate Limits
  slug: parahelp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Parahelp API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 4
  slug: parahelp-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.22
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 81.5
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parahelp Authentication
  slug: parahelp-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Parahelp Domain Security
  slug: parahelp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parahelp Trust Center
  slug: parahelp-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: parahelp-pause-agent-on-session
  slug: parahelp-pause-agent-on-session
  url: https://artifacts.apis.io/parahelp/skills/parahelp-pause-agent-on-session.md
- name: parahelp-run-custom-channel-conversation
  slug: parahelp-run-custom-channel-conversation
  url: https://artifacts.apis.io/parahelp/skills/parahelp-run-custom-channel-conversation.md
slug: parahelp
tags:
- Company
- Customer Service
- AI Agents
- Help Desk
- Ticketing
- MCP
- Automation
website: https://parahelp.com/
---
