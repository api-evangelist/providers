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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 1
  name: SubCenter.io Agentic Access
  operation_count: 49
  slug: subcenter-io-agentic-access
  summary_line: 49 operations · 28 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Activity API from SubCenter.io — 1 operation(s) for activity.
  name: SubCenter.io Activity API
  slug: subcenter-io-activity-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Clients API from SubCenter.io — 5 operation(s) for clients.
  name: SubCenter.io Clients API
  slug: subcenter-io-clients-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Exports API from SubCenter.io — 2 operation(s) for exports.
  name: SubCenter.io Exports API
  slug: subcenter-io-exports-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Invoices API from SubCenter.io — 7 operation(s) for invoices.
  name: SubCenter.io Invoices API
  slug: subcenter-io-invoices-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The People API from SubCenter.io — 6 operation(s) for people.
  name: SubCenter.io People API
  slug: subcenter-io-people-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Seats API from SubCenter.io — 2 operation(s) for seats.
  name: SubCenter.io Seats API
  slug: subcenter-io-seats-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Tools API from SubCenter.io — 5 operation(s) for tools.
  name: SubCenter.io Tools API
  slug: subcenter-io-tools-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Webhooks API from SubCenter.io — 3 operation(s) for webhooks.
  name: SubCenter.io Webhooks API
  slug: subcenter-io-webhooks-api
- baseURL: https://subcenter.io/api/v1/teams
  baseurl_source: declared
  description: The Workspace API from SubCenter.io — 5 operation(s) for workspace.
  name: SubCenter.io Workspace API
  slug: subcenter-io-workspace-api
artifact_total: 27
asyncapis:
- description: ''
  name: Subcenter Io Webhooks
  slug: subcenter-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/subcenter-io/capabilities/subcenter-io-capability-edges.yml
  title: SubCenter.io Business Capability Map
  type: CapabilityMap
  url: capabilities/subcenter-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/subcenter-io/agentic-access/subcenter-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/subcenter-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/subcenter-io/plans/subcenter-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/subcenter-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/rules/subcenter-io-rules.yml
  title: ''
  type: Spectral
  url: rules/subcenter-io-rules.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/json-ld/subcenter-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/subcenter-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/subcenter-io/vocabulary/subcenter-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/subcenter-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/subcenter-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/asyncapi/subcenter-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/subcenter-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/data-model/subcenter-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/subcenter-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/conventions/subcenter-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/subcenter-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/conventions/subcenter-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/subcenter-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/errors/subcenter-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/subcenter-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/subcenter-io/conformance/subcenter-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/subcenter-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/subcenter-io/llms/subcenter-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/subcenter-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/subcenter-io/well-known/subcenter-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/subcenter-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/subcenter-io/hosts/subcenter-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/subcenter-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/subcenter-io/vendors/subcenter-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/subcenter-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://subcenter.io/teams/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://subcenter.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://subcenter.io/teams/developers
- group: auth
  href: https://artifacts.apis.io/subcenter-io/scopes/subcenter-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/subcenter-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/subcenter-io/authentication/subcenter-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/subcenter-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/subcenter-io/security/subcenter-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/subcenter-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subcenter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://subcenter.io/features
- group: start
  title: ''
  type: GettingStarted
  url: https://subcenter.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://subcenter.io/how-to-cancel
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subcenter.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subcenter.io/terms-of-use
created: '2026-11-25'
description: SubCenter.io provides a subscription tracking and management platform that helps individuals and teams monitor software subscriptions, free trials, and recurring payments. The service offers automated reminders, a centralized dashboard, and privacy‑first data handling without linking bank accounts. Founded in 2025 by a husband‑and‑wife engineering team, it is bootstrapped, independent, and operates out of Lithuania. SubCenter.io aims to reduce unwanted charges and simplify subscription oversight for users worldwide.
image: https://subcenter.io/assets/landing-17207b45.webp
json_schemas:
- name: Invoice
  property_count: 14
  slug: subcenter-io-invoice
- name: Person
  property_count: 10
  slug: subcenter-io-person
- name: ToolInput
  property_count: 19
  slug: subcenter-io-tool-input
- name: Tool
  property_count: 20
  slug: subcenter-io-tool
- name: Webhook
  property_count: 10
  slug: subcenter-io-webhook
- name: Workspace
  property_count: 14
  slug: subcenter-io-workspace
jsonld:
- class_count: 16
  name: Subcenter Io Context
  property_count: 97
  slug: subcenter-io-context
layout: provider
modified: '2026-11-25'
name: SubCenter.io
nav: Providers
network: true
overview: 'SubCenter.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activity API, Clients API, Exports API, and 6 more. Tagged areas include Team Expense Tracking and Privacy.


  The SubCenter.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SubCenter.io''s developer surface includes signup flow, pricing, authentication, documentation, getting-started guide, support, and 23 more developer resources.'
plans:
- name: SubCenter.io Plans Pricing
  plan_count: 2
  slug: subcenter-io-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SubCenter.io API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: subcenter-io-rules
scopes:
- name: SubCenter.io Scopes
  scope_count: 7
  slug: subcenter-io-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 48.8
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
    base: 47.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.84
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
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
security:
- kind: authentication
  name: SubCenter.io Authentication
  slug: subcenter-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SubCenter.io Domain Security
  slug: subcenter-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: subcenter-io-create-and-test-webhook
  slug: subcenter-io-create-and-test-webhook
  url: https://artifacts.apis.io/subcenter-io/skills/subcenter-io-create-and-test-webhook.md
- name: subcenter-io-export-data
  slug: subcenter-io-export-data
  url: https://artifacts.apis.io/subcenter-io/skills/subcenter-io-export-data.md
- name: subcenter-io-get-client-billing
  slug: subcenter-io-get-client-billing
  url: https://artifacts.apis.io/subcenter-io/skills/subcenter-io-get-client-billing.md
- name: subcenter-io-offboard-person
  slug: subcenter-io-offboard-person
  url: https://artifacts.apis.io/subcenter-io/skills/subcenter-io-offboard-person.md
slug: subcenter-io
tags:
- Team Expense Tracking
- Privacy
website: https://subcenter.io/
---
