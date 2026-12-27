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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Murmle Agentic Access
  operation_count: 14
  slug: murmle-io-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 2
apis:
- baseURL: https://app.murmle.io/api/public/v1
  baseurl_source: declared
  description: The public api API from Murmle, for public api.
  name: Murmle public API
  slug: murmle-io-public-api-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/murmle-io/agentic-access/murmle-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/murmle-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/murmle-io/rate-limits/murmle-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/murmle-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/murmle-io/plans/murmle-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/murmle-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/rules/murmle-io-rules.yml
  title: ''
  type: Spectral
  url: rules/murmle-io-rules.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/json-ld/murmle-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/murmle-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/murmle-io/vocabulary/murmle-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/murmle-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/murmle-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/data-model/murmle-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/murmle-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/components/murmle-io-components.yml
  title: ''
  type: Components
  url: components/murmle-io-components.yml
- group: operate
  href: https://artifacts.apis.io/murmle-io/changelog/murmle-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/murmle-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/conventions/murmle-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/murmle-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://murmle.io/trust/#report
- group: auth
  href: https://artifacts.apis.io/murmle-io/authentication/murmle-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/murmle-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/murmle-io/scopes/murmle-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/murmle-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/murmle-io/lifecycle/murmle-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/murmle-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/lifecycle/murmle-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/murmle-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/errors/murmle-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/murmle-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/murmle-io/conformance/murmle-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/murmle-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/murmle-io/overlays/murmle-io-public-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/murmle-io-public-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/murmle-io/llms/murmle-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/murmle-io-llms.txt
- group: build
  href: https://artifacts.apis.io/murmle-io/mcp/murmle-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/murmle-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/murmle-io/well-known/murmle-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/murmle-io-security.txt
- group: auth
  href: https://artifacts.apis.io/murmle-io/well-known/murmle-io-get-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/murmle-io-get-security.txt
- group: agent
  href: https://artifacts.apis.io/murmle-io/well-known/murmle-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/murmle-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/murmle-io/hosts/murmle-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/murmle-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/murmle-io/integrations/murmle-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/murmle-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/murmle-io/security/murmle-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/murmle-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/murmle-io/security/murmle-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murmle-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://murmle.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.murmle.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.murmle.io/integration/api-reference/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.murmle.io/releases/
- group: build
  title: ''
  type: Integrations
  url: https://murmle.io/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://murmle.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://get.murmle.io/
- group: start
  title: ''
  type: Login
  url: https://app.murmle.io/login
- group: company
  title: ''
  type: Blog
  url: https://murmle.io/updates/
- group: operate
  title: ''
  type: Contact
  url: https://murmle.io/contact/
- group: auth
  title: ''
  type: TrustCenter
  url: https://murmle.io/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murmle.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://murmle.io/privacy/
created: '2026-12-25'
description: Murmle is an audience engagement platform for live polls, quizzes, surveys, Q&A and word clouds in meetings, training, town halls, classrooms and events. Participants join from their own devices with a session code and no app or account. Murmle publishes developer documentation with a REST API reference, an integration contract, webhooks and embedding, plus a Model Context Protocol (MCP) server that connects it to AI assistants such as Claude, ChatGPT and Cursor.
image: https://murmle.io/og-image.jpg
json_schemas:
- name: IntegrationRegisterIn
  property_count: 6
  slug: murmle-io-integration-register-in
- name: SessionCreate
  property_count: 3
  slug: murmle-io-session-create
jsonld:
- class_count: 7
  name: Murmle Io Context
  property_count: 15
  slug: murmle-io-context
layout: provider
mcp_servers:
- description: Murmle's official hosted Model Context Protocol server. A user adds it as a custom/remote connector in Claude, ChatGPT (developer mode), Cursor or any MCP client, signs in with OAuth, picks one worksp
  name: Murmle MCP server
  slug: murmle
modified: '2026-12-25'
name: Murmle
nav: Providers
network: true
overview: 'Murmle publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: public API. Tagged areas include Company, Audience Engagement, Live Polling, Quizzes, and Surveys.


  The Murmle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Murmle''s developer surface includes changelog, authentication, documentation, API reference, pricing, signup flow, engineering blog, and 34 more developer resources.'
plans:
- name: Murmle Plans Pricing
  plan_count: 5
  slug: murmle-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Murmle Rate Limits
  slug: murmle-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Murmle API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: murmle-io-rules
scopes:
- name: Murmle Scopes
  scope_count: 6
  slug: murmle-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.8
      facet: regulatory
      mean: 18.4
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.91
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 74.1
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 50.0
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
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Murmle Authentication
  slug: murmle-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Murmle Domain Security
  slug: murmle-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Murmle Vulnerability Disclosure
  slug: murmle-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: murmle-io-read-session-results
  slug: murmle-io-read-session-results
  url: https://artifacts.apis.io/murmle-io/skills/murmle-io-read-session-results.md
- name: murmle-io-register-an-integration-and-pull-outcomes
  slug: murmle-io-register-an-integration-and-pull-outcomes
  url: https://artifacts.apis.io/murmle-io/skills/murmle-io-register-an-integration-and-pull-outcomes.md
- name: murmle-io-run-a-live-session
  slug: murmle-io-run-a-live-session
  url: https://artifacts.apis.io/murmle-io/skills/murmle-io-run-a-live-session.md
slug: murmle-io
tags:
- Company
- Audience Engagement
- Live Polling
- Quizzes
- Surveys
- Q&A
- Event
- Education
- MCP
website: https://murmle.io/
---
