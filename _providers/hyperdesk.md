---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://platform.hyperdesk.com/api/v1
  baseurl_source: declared
  description: The Hyperdesk API runs every Hyperdesk capability - candidates, applications and pipeline, jobs, interviews and scheduling, feedback, offers and approvals, email and sequences, sourcing, reports and a
  name: Hyperdesk API
  slug: hyperdesk-api
- description: Hyperdesk's remote MCP server (Streamable HTTP) at https://platform.hyperdesk.com/api/mcp/v1 exposes the same capabilities as the API as tools (capability ids with dots turned into underscores), signe
  name: Hyperdesk MCP Server
  slug: hyperdesk-mcp-server
- description: SCIM 2.0 user provisioning for Hyperdesk, so an identity provider such as Okta or Entra ID can add and deactivate people; each organization has its own SCIM token, made by an admin and shown once.
  name: Hyperdesk SCIM API
  slug: hyperdesk-scim-api
artifact_total: 17
asyncapis:
- description: ''
  name: Hyperdesk Webhooks
  slug: hyperdesk-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hyperdesk/capabilities/hyperdesk-capability-edges.yml
  title: Hyperdesk Business Capability Map
  type: CapabilityMap
  url: capabilities/hyperdesk-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/hyperdesk/rate-limits/hyperdesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hyperdesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hyperdesk/plans/hyperdesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyperdesk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/rules/hyperdesk-rules.yml
  title: ''
  type: Spectral
  url: rules/hyperdesk-rules.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/json-ld/hyperdesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hyperdesk-context.jsonld
- group: design
  href: https://artifacts.apis.io/hyperdesk/vocabulary/hyperdesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hyperdesk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hyperdesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/asyncapi/hyperdesk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hyperdesk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/data-model/hyperdesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hyperdesk-data-model.yml
- group: build
  href: https://artifacts.apis.io/hyperdesk/cli/hyperdesk-cli.yml
  title: ''
  type: CLI
  url: cli/hyperdesk-cli.yml
- group: operate
  href: https://artifacts.apis.io/hyperdesk/changelog/hyperdesk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hyperdesk-changelog.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/conventions/hyperdesk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hyperdesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/conventions/hyperdesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hyperdesk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hyperdesk/authentication/hyperdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hyperdesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hyperdesk/scopes/hyperdesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hyperdesk-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hyperdesk/lifecycle/hyperdesk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hyperdesk-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://platform.hyperdesk.com/api/status
- group: design
  href: https://artifacts.apis.io/hyperdesk/lifecycle/hyperdesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hyperdesk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/errors/hyperdesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hyperdesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hyperdesk/conformance/hyperdesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hyperdesk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hyperdesk/llms/hyperdesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hyperdesk-llms.txt
- group: build
  href: https://artifacts.apis.io/hyperdesk/mcp/hyperdesk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hyperdesk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hyperdesk/mcp/hyperdesk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hyperdesk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hyperdesk/well-known/hyperdesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hyperdesk-well-known.yml
- group: other
  href: https://artifacts.apis.io/hyperdesk/hosts/hyperdesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperdesk-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyperdesk/integrations/hyperdesk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperdesk-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hyperdesk/vendors/hyperdesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperdesk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hyperdesk/security/hyperdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperdesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperdesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hyperdesk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hyperdesk.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://hyperdesk.com/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://hyperdesk.com/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://hyperdesk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://app.hyperdesk.com/help
- group: company
  title: ''
  type: Blog
  url: https://hyperdesk.com/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hyperdesk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hyperdesk.com/privacy
- group: build
  title: ''
  type: Integrations
  url: https://hyperdesk.com/integrations
created: '2026-12-09'
description: 'Hyperdesk is an AI-native applicant tracking system (ATS) for startups, built for humans and agents: agents source candidates, review applications against a role''s must-haves, find interview times and draft interview notes, while the hiring team approves their moves. Every capability is exposed the same way through a JSON-over-HTTP API with Ashby-style method names, a remote MCP server with OAuth or API keys, a command line and signed webhooks, with dry runs, idempotency keys and seven-day undo on writes. Access is by invitation. Hyperdesk is operated by 26 Ventures SAPI de CV, doing business as Hyperdesk, in San Francisco, and is backed by Y Combinator.'
image: https://hyperdesk.com/og/ats-home.png?v=2
json_schemas:
- name: SuccessEnvelope
  property_count: 7
  slug: hyperdesk-success-envelope
jsonld:
- class_count: 2
  name: Hyperdesk Context
  property_count: 9
  slug: hyperdesk-context
layout: provider
mcp_servers:
- description: Remote MCP server at platform.hyperdesk.com over streamable HTTP requiring OAuth; 129 tools listed.
  name: Hyperdesk MCP Server
  slug: hyperdesk
modified: '2026-12-09'
name: Hyperdesk
nav: Providers
network: true
overview: 'Hyperdesk is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Applicant Tracking, Recruiting, Hiring, Human Resources, and AI Agents.


  The Hyperdesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Hyperdesk''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: Hyperdesk Plans Pricing
  plan_count: 12
  slug: hyperdesk-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Hyperdesk Rate Limits
  slug: hyperdesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Hyperdesk API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: hyperdesk-rules
scopes:
- name: Hyperdesk Scopes
  scope_count: 41
  slug: hyperdesk-scopes
  summary_line: 41 scopes
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 18.8
      score: 29.1
      weight: 0.15
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.71
  coverage:
    artifact_dirs: 31
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.0
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 71.4
  previous_composite: 50.7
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
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hyperdesk Authentication
  slug: hyperdesk-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Hyperdesk Domain Security
  slug: hyperdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hyperdesk
  slug: hyperdesk-connect-an-agent
  url: https://artifacts.apis.io/hyperdesk/skills/hyperdesk-connect-an-agent.md
- name: hyperdesk-make-and-approve-an-offer
  slug: hyperdesk-make-and-approve-an-offer
  url: https://artifacts.apis.io/hyperdesk/skills/hyperdesk-make-and-approve-an-offer.md
- name: hyperdesk-move-candidate-through-pipeline
  slug: hyperdesk-move-candidate-through-pipeline
  url: https://artifacts.apis.io/hyperdesk/skills/hyperdesk-move-candidate-through-pipeline.md
- name: hyperdesk-schedule-an-interview
  slug: hyperdesk-schedule-an-interview
  url: https://artifacts.apis.io/hyperdesk/skills/hyperdesk-schedule-an-interview.md
slug: hyperdesk
tags:
- Applicant Tracking
- Recruiting
- Hiring
- Human Resources
- AI Agents
- MCP
- Webhook
- Company
website: https://hyperdesk.com/
---
