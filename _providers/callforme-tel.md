---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: CallForMe Agentic Access
  operation_count: 15
  slug: callforme-tel-agentic-access
  summary_line: 15 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://callforme.tel
  baseurl_source: declared
  description: The Account API from CallForMe — 1 operation(s) for account.
  name: CallForMe Account API
  slug: callforme-tel-account-api
- baseURL: https://callforme.tel
  baseurl_source: declared
  description: The Batches API from CallForMe — 2 operation(s) for batches.
  name: CallForMe Batches API
  slug: callforme-tel-batches-api
- baseURL: https://callforme.tel
  baseurl_source: declared
  description: The Businesses API from CallForMe — 1 operation(s) for businesses.
  name: CallForMe Businesses API
  slug: callforme-tel-businesses-api
- baseURL: https://callforme.tel
  baseurl_source: declared
  description: The Calls API from CallForMe — 8 operation(s) for calls.
  name: CallForMe Calls API
  slug: callforme-tel-calls-api
- baseURL: https://callforme.tel
  baseurl_source: declared
  conformant_ops: 1
  description: The Pricing API from CallForMe — 1 operation(s) for pricing.
  name: CallForMe Pricing API
  slug: callforme-tel-pricing-api
- baseURL: https://callforme.tel
  baseurl_source: declared
  description: The Setups API from CallForMe — 1 operation(s) for setups.
  name: CallForMe Setups API
  slug: callforme-tel-setups-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/callforme-tel/capabilities/callforme-tel-capability-edges.yml
  title: CallForMe Business Capability Map
  type: CapabilityMap
  url: capabilities/callforme-tel-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://callforme.tel/mcp
- group: auth
  href: https://artifacts.apis.io/callforme-tel/scopes/callforme-tel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/callforme-tel-scopes.yml
- group: agent
  href: https://artifacts.apis.io/callforme-tel/agentic-access/callforme-tel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/callforme-tel-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/callforme-tel/rate-limits/callforme-tel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/callforme-tel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/callforme-tel/plans/callforme-tel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/callforme-tel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/rules/callforme-tel-rules.yml
  title: ''
  type: Spectral
  url: rules/callforme-tel-rules.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/json-ld/callforme-tel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/callforme-tel-context.jsonld
- group: design
  href: https://artifacts.apis.io/callforme-tel/vocabulary/callforme-tel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/callforme-tel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/callforme-tel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/data-model/callforme-tel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/callforme-tel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/callforme-tel/changelog/callforme-tel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/callforme-tel-changelog.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/conventions/callforme-tel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/callforme-tel-conventions.yml
- group: start
  href: https://artifacts.apis.io/callforme-tel/sandbox/callforme-tel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/callforme-tel-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://callforme.tel/docs/safety-and-disclosure
- group: operate
  href: https://artifacts.apis.io/callforme-tel/lifecycle/callforme-tel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/callforme-tel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/lifecycle/callforme-tel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/callforme-tel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/errors/callforme-tel-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/callforme-tel-error-codes.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/errors/callforme-tel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/callforme-tel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/callforme-tel/conformance/callforme-tel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callforme-tel-conformance.yml
- group: other
  href: https://artifacts.apis.io/callforme-tel/overlays/callforme-tel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/callforme-tel-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/callforme-tel/llms/callforme-tel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callforme-tel-llms.txt
- group: build
  href: https://artifacts.apis.io/callforme-tel/mcp/callforme-tel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/callforme-tel-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/callforme-tel/well-known/callforme-tel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callforme-tel-security.txt
- group: agent
  href: https://artifacts.apis.io/callforme-tel/well-known/callforme-tel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callforme-tel-well-known.yml
- group: other
  href: https://artifacts.apis.io/callforme-tel/hosts/callforme-tel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callforme-tel-hosts.yml
- group: build
  href: https://artifacts.apis.io/callforme-tel/integrations/callforme-tel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/callforme-tel-integration-edges.yml
- group: build
  title: ''
  type: SDKs
  url: https://callforme.tel/call/libraries
- group: auth
  href: https://artifacts.apis.io/callforme-tel/authentication/callforme-tel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/callforme-tel-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://callforme.tel/
- group: auth
  href: https://artifacts.apis.io/callforme-tel/security/callforme-tel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callforme-tel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callforme-tel/security/callforme-tel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callforme-tel-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://callforme.tel/docs
- group: docs
  title: ''
  type: APIReference
  url: https://callforme.tel/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://callforme.tel/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://callforme.tel/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://callforme.tel/docs/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://callforme.tel/status
- group: company
  title: ''
  type: Newsroom
  url: https://callforme.tel/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/callforme-tel
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callforme.tel/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callforme.tel/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://callforme.tel/llms.txt
- group: operate
  title: ''
  type: FAQ
  url: https://callforme.tel/docs/faq
- group: operate
  title: ''
  type: Support
  url: https://callforme.tel/docs/faq
- group: company
  title: ''
  type: Blog
  url: https://callforme.tel/guides
- group: other
  title: ''
  type: RSSFeed
  url: https://callforme.tel/feed.xml
- group: company
  title: ''
  type: About
  url: https://callforme.tel/about
- group: commercial
  href: https://artifacts.apis.io/callforme-tel/terms/callforme-tel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callforme-tel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callforme-tel/privacy/callforme-tel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callforme-tel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callforme-tel/eligibility/callforme-tel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callforme-tel-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/callforme-tel/callforme
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://callforme.tel/.well-known/agent-skills/index.json
created: '2026-11-03'
description: 'CallForMe (callforme.tel), operated by Great Work LLC, gives AI agents such as Claude, ChatGPT and Codex a phone: a voice assistant calls US and Canadian businesses for quotes, bookings and cancellations, navigates phone menus, waits on hold, asks the agent mid-call for missing information, and returns a transcript plus structured answers. It can call up to 100 places at once (call_around) and switches to Spanish live. It is offered as a remote MCP server (https://callforme.tel/mcp), an agent skill, and a REST API at https://callforme.tel/v1 with a published OpenAPI document. Pricing is prepaid: $1 per answered call including the first 2 minutes, then $0.40 a minute.'
finops:
- has_sources: true
  method: derived
  name: CallForMe Finops
  primary_unit: ''
  service_category: ''
  slug: callforme-tel-finops
  template: true
image: https://callforme.tel/og.png
json_schemas:
- name: Account
  property_count: 9
  slug: callforme-tel-account
- name: Business
  property_count: 14
  slug: callforme-tel-business
- name: Call
  property_count: 24
  slug: callforme-tel-call
- name: CallStarted
  property_count: 9
  slug: callforme-tel-call-started
- name: Plan
  property_count: 11
  slug: callforme-tel-plan
- name: Pricing
  property_count: 7
  slug: callforme-tel-pricing
jsonld:
- class_count: 10
  name: Callforme Tel Context
  property_count: 86
  slug: callforme-tel-context
layout: provider
mcp_servers:
- description: ''
  name: CallForMe MCP Server
  slug: mcp
modified: '2026-11-03'
name: CallForMe
nav: Providers
network: true
overview: 'CallForMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Batches API, Businesses API, and 3 more. Tagged areas include Company, AI Agents, Voice, Phone Calls, and Telephony.


  The CallForMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CallForMe''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 46 more developer resources.'
plans:
- name: CallForMe Plans Pricing
  plan_count: 1
  slug: callforme-tel-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 7
  name: CallForMe Rate Limits
  slug: callforme-tel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CallForMe API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: callforme-tel-rules
scopes:
- name: CallForMe Scopes
  scope_count: 1
  slug: callforme-tel-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.36
  coverage:
    artifact_dirs: 42
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 62.2
    discoverability: 86.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/callforme-tel/callforme-tel-2026-12-08T195220.png
security:
- kind: authentication
  name: CallForMe Authentication
  slug: callforme-tel-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: CallForMe Domain Security
  slug: callforme-tel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CallForMe Vulnerability Disclosure
  slug: callforme-tel-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: call-around
  slug: callforme-tel-call-around
  url: https://artifacts.apis.io/callforme-tel/skills/callforme-tel-call-around.md
- name: check-balance-and-pricing
  slug: callforme-tel-check-balance-and-pricing
  url: https://artifacts.apis.io/callforme-tel/skills/callforme-tel-check-balance-and-pricing.md
- name: place-and-follow-a-call
  slug: callforme-tel-place-and-follow-a-call
  url: https://artifacts.apis.io/callforme-tel/skills/callforme-tel-place-and-follow-a-call.md
- name: redial-and-share
  slug: callforme-tel-redial-and-share
  url: https://artifacts.apis.io/callforme-tel/skills/callforme-tel-redial-and-share.md
slug: callforme-tel
tags:
- Company
- AI Agents
- Voice
- Phone Calls
- Telephony
- MCP
- REST API
website: https://callforme.tel/
---
