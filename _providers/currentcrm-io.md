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
  band: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Current Agentic Access
  operation_count: 23
  slug: currentcrm-io-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- description: 'Current for Claude: a remote Model Context Protocol connector, listed in Claude''s connector directory, that lets an assistant read the call list, brief on prospects, log call outcomes, add notes, set '
  name: Current MCP Server
  slug: current-mcp
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The activity API from Current, for activity.
  name: Current Activity API
  slug: currentcrm-io-activity-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The calls API from Current, for calls.
  name: Current Calls API
  slug: currentcrm-io-calls-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The me API from Current, for me.
  name: Current Me API
  slug: currentcrm-io-me-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The numbers API from Current, for numbers.
  name: Current Numbers API
  slug: currentcrm-io-numbers-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The people API from Current, for people.
  name: Current People API
  slug: currentcrm-io-people-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The prospects API from Current, for prospects.
  name: Current Prospects API
  slug: currentcrm-io-prospects-api
- baseURL: https://currentcrm.io/api/v1
  baseurl_source: declared
  description: The webhooks API from Current, for webhooks.
  name: Current Webhooks API
  slug: currentcrm-io-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Currentcrm Io Webhooks
  slug: currentcrm-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/currentcrm-io/mcp/currentcrm-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/currentcrm-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/currentcrm-io/agentic-access/currentcrm-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/currentcrm-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/currentcrm-io/rate-limits/currentcrm-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/currentcrm-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/currentcrm-io/plans/currentcrm-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/currentcrm-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/rules/currentcrm-io-rules.yml
  title: ''
  type: Spectral
  url: rules/currentcrm-io-rules.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/json-ld/currentcrm-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/currentcrm-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/currentcrm-io/vocabulary/currentcrm-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/currentcrm-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/currentcrm-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/asyncapi/currentcrm-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/currentcrm-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/data-model/currentcrm-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/currentcrm-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/currentcrm-io/changelog/currentcrm-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/currentcrm-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/conventions/currentcrm-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/currentcrm-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/conventions/currentcrm-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/currentcrm-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/currentcrm-io/scopes/currentcrm-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/currentcrm-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/lifecycle/currentcrm-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/currentcrm-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/errors/currentcrm-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/currentcrm-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/currentcrm-io/conformance/currentcrm-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/currentcrm-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/currentcrm-io/overlays/currentcrm-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/currentcrm-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/currentcrm-io/llms/currentcrm-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/currentcrm-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/currentcrm-io/well-known/currentcrm-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/currentcrm-io-security.txt
- group: agent
  href: https://artifacts.apis.io/currentcrm-io/well-known/currentcrm-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/currentcrm-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/currentcrm-io/hosts/currentcrm-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/currentcrm-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/currentcrm-io/integrations/currentcrm-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/currentcrm-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/currentcrm-io/vendors/currentcrm-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/currentcrm-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/currentcrm-io/authentication/currentcrm-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/currentcrm-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/currentcrm-io/security/currentcrm-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/currentcrm-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/currentcrm-io/security/currentcrm-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/currentcrm-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://currentcrm.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://currentcrm.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://currentcrm.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://currentcrm.io/developers.md
- group: operate
  title: ''
  type: Support
  url: https://currentcrm.io/help
- group: commercial
  title: ''
  type: Pricing
  url: https://currentcrm.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://currentcrm.io/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://currentcrm.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://currentcrm.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://currentcrm.io/security
- group: start
  title: ''
  type: SignUp
  url: https://currentcrm.io/login?new=1
- group: start
  title: ''
  type: Login
  url: https://currentcrm.io/login
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://currentcrm.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://currentcrm.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://currentcrm.io/security
- group: other
  title: ''
  type: ExitAssistance
  url: https://currentcrm.io/privacy
created: '2026-12-24'
description: 'Current (Current CRM, currentcrm.io) is a cold-calling CRM and power dialer for B2B sales teams, agencies and real estate investors, run by Mirabal Ventures LLC in Phoenix, Arizona. It is built to be used from Claude and other AI assistants as well as by hand: a remote MCP connector at currentcrm.io/mcp (OAuth) runs a calling day from chat, and a versioned REST API (v1) with bearer API keys reads and updates prospects, people, phone numbers, call outcomes, notes, follow-ups and activity history, with signed webhooks for prospect and call events. Calls run through the customer''s own Twilio account.'
image: https://currentcrm.io/og-image.png?v=2
json_schemas:
- name: activity
  property_count: 8
  slug: currentcrm-io-activity
- name: call
  property_count: 11
  slug: currentcrm-io-call
- name: person
  property_count: 8
  slug: currentcrm-io-person
- name: phone_number
  property_count: 5
  slug: currentcrm-io-phone-number
- name: prospect
  property_count: 25
  slug: currentcrm-io-prospect
- name: webhook
  property_count: 9
  slug: currentcrm-io-webhook
jsonld:
- class_count: 8
  name: Currentcrm Io Context
  property_count: 47
  slug: currentcrm-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at currentcrm.io over streamable HTTP requiring OAuth.
  name: Current MCP Server
  slug: current-crm
modified: '2026-12-24'
name: Current
nav: Providers
network: true
overview: 'Current publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Calls API, Me API, and 5 more. Tagged areas include Company, CRM, Sales, Power Dialer, and Cold-Calling.


  The Current catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Current''s developer surface includes changelog, authentication, documentation, API reference, support, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Current Plans Pricing
  plan_count: 2
  slug: currentcrm-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Current Rate Limits
  slug: currentcrm-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Current API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 1
  slug: currentcrm-io-rules
scopes:
- name: Current Scopes
  scope_count: 1
  slug: currentcrm-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.26
      facet: regulatory
      mean: 13.2
      score: 48.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 48.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Current Authentication
  slug: currentcrm-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Current Domain Security
  slug: currentcrm-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Current Vulnerability Disclosure
  slug: currentcrm-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: add-prospect-from-form
  slug: currentcrm-io-add-prospect-from-form
  url: https://artifacts.apis.io/currentcrm-io/skills/currentcrm-io-add-prospect-from-form.md
- name: log-call-outcome
  slug: currentcrm-io-log-call-outcome
  url: https://artifacts.apis.io/currentcrm-io/skills/currentcrm-io-log-call-outcome.md
- name: manage-webhooks
  slug: currentcrm-io-manage-webhooks
  url: https://artifacts.apis.io/currentcrm-io/skills/currentcrm-io-manage-webhooks.md
- name: sync-prospects
  slug: currentcrm-io-sync-prospects
  url: https://artifacts.apis.io/currentcrm-io/skills/currentcrm-io-sync-prospects.md
slug: currentcrm-io
tags:
- Company
- CRM
- Sales
- Power Dialer
- Cold-Calling
- Telephony
- MCP
- Webhook
website: https://currentcrm.io/
---
